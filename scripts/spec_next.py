#!/usr/bin/env python3
"""Teotl Zero-Token DAG Resolver: .specs/backlog/tickets.toml -> .specs/NEXT.md."""

import argparse
from collections import defaultdict, deque
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import tomllib

ROOT = Path(__file__).resolve().parent.parent
SPECS_DIR = ROOT / ".specs"
MASTER_BOARD = SPECS_DIR / "backlog" / "tickets.toml"
OUTPUT_MD = SPECS_DIR / "NEXT.md"


def normalize_after(val: object) -> list[str]:
    if not val:
        return []
    if isinstance(val, str):
        return [val.strip()] if val.strip() else []
    if isinstance(val, list):
        return [str(x).strip() for x in val if str(x).strip()]
    return []


def extract_md_title(md_path: Path) -> str:
    if not md_path.exists():
        return ""
    for line in md_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def find_story_plan(epic_dir: Path, story_id: str) -> str:
    slug = story_id.lower()
    candidates = [
        epic_dir / f"story-{slug}-plan.md",
        epic_dir / "stories" / f"{story_id}.md",
        *sorted(epic_dir.glob(f"story-{slug}*.md")),
    ]
    for c in candidates:
        if c.exists():
            return str(c.relative_to(ROOT))
    return ""


def load_epic_details(board_rel: str) -> dict[str, dict]:
    if not board_rel:
        return {}
    board_path = (MASTER_BOARD.parent / board_rel).resolve()
    if not board_path.exists():
        return {}
    data = tomllib.loads(board_path.read_text(encoding="utf-8"))
    details: dict[str, dict] = {}
    for item in data.get("stories", []):
        if isinstance(item, dict) and item.get("id"):
            details[item["id"]] = item
    return details


def load_tickets() -> tuple[dict[str, dict], set[str]]:
    data = tomllib.loads(MASTER_BOARD.read_text(encoding="utf-8"))
    epics = {e["id"]: e for e in data.get("epics", []) if isinstance(e, dict) and e.get("id")}
    done_epics = {
        eid for eid, e in epics.items() if str(e.get("status", "")).upper() == "DONE"
    }
    epic_cache: dict[str, dict[str, dict]] = {}
    tickets: dict[str, dict] = {}

    for item in data.get("stories", []):
        tid = item.get("id")
        if not tid:
            continue
        epic_id = item.get("epic", "")
        board_rel = item.get("board", "")
        if board_rel and board_rel not in epic_cache:
            epic_cache[board_rel] = load_epic_details(board_rel)

        extra = epic_cache.get(board_rel, {}).get(tid, {})
        epic_dir = (MASTER_BOARD.parent / board_rel).resolve().parent if board_rel else SPECS_DIR
        plan_path = item.get("plan") or extra.get("plan") or find_story_plan(epic_dir, tid)
        title = (
            item.get("title")
            or extra.get("title")
            or extra.get("summary")
            or (extract_md_title(ROOT / plan_path) if plan_path else "")
        )

        # Combine story-level `after` with parent epic-level `after`
        story_after = normalize_after(item.get("after"))
        epic_after = normalize_after(epics.get(epic_id, {}).get("after"))

        tickets[tid] = {
            "id": tid,
            "epic": epic_id,
            "title": title,
            "status": str(item.get("status", "DRAFT")).upper(),
            "hitl": bool(item.get("hitl", False)),
            "after": list(dict.fromkeys(story_after + epic_after)),
            "board": str((MASTER_BOARD.parent / board_rel).resolve().relative_to(ROOT)) if board_rel else "",
            "plan": plan_path,
        }
    return tickets, done_epics


def topological_order(tickets: dict[str, dict]) -> list[str]:
    in_degree = {tid: 0 for tid in tickets}
    dependents: dict[str, list[str]] = defaultdict(list)

    for tid, t in tickets.items():
        for dep in t["after"]:
            if dep in tickets:
                in_degree[tid] += 1
                dependents[dep].append(tid)

    queue = deque(sorted(tid for tid, deg in in_degree.items() if deg == 0))
    order: list[str] = []
    while queue:
        curr = queue.popleft()
        order.append(curr)
        for nxt in sorted(dependents[curr]):
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    for tid in sorted(tickets):
        if tid not in order:
            order.append(tid)
    return order


def build_prompt(auto_close: list[dict], ready_to_build: list[dict], ready_to_approve: list[dict]) -> str:
    if auto_close:
        ids = ", ".join(t["id"] for t in auto_close)
        return (
            "Spawn `product-owner` (`gpt-6-luna` / `low`) to:\n"
            f"- Mark {ids} as `DONE` across story plans, both ticket boards, and initiative tables.\n"
            "- Run `make teotl-next` to refresh `.specs/NEXT.md`.\n"
            "Do not modify application source code."
        )
    if ready_to_build:
        nxt = ready_to_build[0]
        sid = nxt["id"]
        plan_ref = f" in `{nxt['plan']}`" if nxt["plan"] else ""
        return (
            f"# Step 1 — Developer (fresh session on `gpt-6.2-sol` / `medium`):\n"
            f"Spawn `developer` (`gpt-6.2-sol` / `medium`) to implement `{sid}` according to its approved story plan{plan_ref} (and `.factory/runs/{sid}-qa.md` if present).\n"
            "- Do NOT spawn `tester` inside this session; write changed file paths to `.factory/runs/{sid}-dev.md` and stop.\n\n"
            f"# Step 2 — Tester (separate fresh session on `gpt-6-luna` / `low`):\n"
            f"Spawn `tester` (`gpt-6-luna` / `low`) to verify `{sid}` using `.factory/runs/{sid}-dev.md`.\n"
            f"- Run ONLY targeted `pytest` (`-q --tb=short`) and `ruff check` on changed files.\n"
            f"- Save structured PASS/FAIL findings to `.factory/runs/{sid}-qa.md`. If PASS, mark `{sid}` as `BUILT` across boards/plans and run `make teotl-next`."
        )
    if ready_to_approve:
        nxt = ready_to_approve[0]
        plan_ref = f" (`{nxt['plan']}`)" if nxt["plan"] else ""
        return (
            "Spawn `product-owner` (`gpt-6-luna` / `low`) to:\n"
            f"- Review `{nxt['id']}`{plan_ref} and promote it to `APPROVED` across its story plan, both ticket boards, and the initiative table.\n"
            "- Run `make teotl-next` to refresh `.specs/NEXT.md`.\n"
            "Do not modify application source code."
        )
    return "# All unblocked stories are either DONE, DEFERRED, or awaiting HITL sign-off."
# def build_prompt(auto_close: list[dict], ready_to_build: list[dict], ready_to_approve: list[dict]) -> str:
#     if auto_close:
#         ids = ", ".join(t["id"] for t in auto_close)
#         return (
#             "Spawn `product-owner` (`gpt-6-luna` / `low`) to:\n"
#             f"- Mark {ids} as `DONE` across story plans, both ticket boards, and initiative tables.\n"
#             "- Run `make teotl-next` to refresh `.specs/NEXT.md`.\n"
#             "Do not modify application source code."
#         )
#     if ready_to_build:
#         nxt = ready_to_build[0]
#         plan_ref = f" in `{nxt['plan']}`" if nxt["plan"] else ""
#         return (
#             f"Implement `{nxt['id']}` directly in this session according to its approved story plan{plan_ref} (do NOT spawn subagents).\n"
#             "- Follow `AGENTS.md` rules and add targeted unit/integration tests.\n"
#             "- Run ONLY `pytest` on the targeted test file(s) (`-q --tb=short`) and `ruff check` on changed files only.\n"
#             "- Update the story plan, both ticket boards, and the initiative table to `BUILT`, then run `make teotl-next`."
#         )
#     if ready_to_approve:
#         nxt = ready_to_approve[0]
#         plan_ref = f" (`{nxt['plan']}`)" if nxt["plan"] else ""
#         return (
#             "Execute directly in this session on `gpt-6-luna` (`low` reasoning) without spawning subagents:\n"
#             f"- Review `{nxt['id']}`{plan_ref} and promote it to `APPROVED` across its story plan, both ticket boards, and the initiative table.\n"
#             "- Run `make teotl-next` to refresh `.specs/NEXT.md`.\n"
#             "Do not modify application source code."
#         )
#     return "# All unblocked stories are either DONE, DEFERRED, or awaiting HITL sign-off."


def generate_summary(tickets: dict[str, dict], done_epics: set[str]) -> tuple[str, str]:
    order = topological_order(tickets)
    done_ids = {tid for tid, t in tickets.items() if t["status"] == "DONE"} | done_epics
    active_total = sum(1 for t in tickets.values() if t["status"] != "DEFERRED")
    done_stories_count = sum(1 for t in tickets.values() if t["status"] == "DONE")

    auto_close, hitl_signoff, ready_to_build, ready_to_approve, blocked, deferred = [], [], [], [], [], []

    for tid in order:
        t = tickets[tid]
        st = t["status"]
        unmet = [d for d in t["after"] if d not in done_ids]

        if st == "DONE":
            continue
        if st == "DEFERRED":
            deferred.append(t)
        elif st == "BUILT":
            (hitl_signoff if t["hitl"] else auto_close).append(t)
        elif st == "APPROVED":
            (blocked if unmet else ready_to_build).append((t, unmet) if unmet else t)
        else:
            (blocked if unmet else ready_to_approve).append((t, unmet) if unmet else t)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Teotl Execution Queue (`.specs/NEXT.md`)",
        f"_Auto-generated at {now} by `make teotl-next` • {done_stories_count}/{active_total} active stories DONE ({len(deferred)} deferred)_",
        "",
    ]

    def fmt_row(t: dict, extra: str = "") -> str:
        title_part = f": {t['title']}" if t["title"] else ""
        plan_part = f" — `{t['plan']}`" if t["plan"] else ""
        return f"- **{t['id']}**{title_part} _({t['epic']})_ {plan_part}{extra}".rstrip()

    lines.append("## 1. Auto-Closable (`BUILT` + `hitl = false` -> Flip to `DONE`)")
    lines.extend([fmt_row(t) for t in auto_close] or ["- _None_"])
    lines.append("")

    lines.append("## 2. Waiting on Manual Sign-Off (`BUILT` + `hitl = true`)")
    lines.extend([fmt_row(t) for t in hitl_signoff] or ["- _None_"])
    lines.append("")

    lines.append("## 3. Ready to Build Now (`APPROVED` + Dependencies Met)")
    lines.extend([fmt_row(t) for t in ready_to_build] or ["- _None_"])
    lines.append("")

    lines.append("## 4. Ready to Approve (`DRAFT` + Dependencies Met -> `product-owner`)")
    lines.extend([fmt_row(t) for t in ready_to_approve] or ["- _None_"])
    lines.append("")

    lines.append("## 5. Blocked (`after` Dependencies Pending)")
    lines.extend([fmt_row(t, f" — _waiting on: {', '.join(u)}_") for t, u in blocked] or ["- _None_"])
    lines.append("")

    if deferred:
        lines.append("## 6. Deferred")
        lines.extend([fmt_row(t) for t in deferred])
        lines.append("")

    prompt = build_prompt(auto_close, ready_to_build, ready_to_approve)
    lines.append("## Recommended Next Codex Command")
    lines.append("```text")
    lines.append(prompt)
    lines.append("```")

    return "\n".join(lines) + "\n", prompt


def main() -> int:
    parser = argparse.ArgumentParser(description="Teotl zero-token spec DAG resolver.")
    parser.add_argument("--prompt", action="store_true", help="Print only the next Codex prompt.")
    parser.add_argument("--json", action="store_true", help="Print parsed tickets as JSON.")
    args = parser.parse_args()

    if not MASTER_BOARD.exists():
        print(f"Error: {MASTER_BOARD} not found", file=sys.stderr)
        return 1

    tickets, done_epics = load_tickets()
    summary, prompt = generate_summary(tickets, done_epics)
    OUTPUT_MD.write_text(summary, encoding="utf-8")

    if args.json:
        print(json.dumps(list(tickets.values()), indent=2))
    elif args.prompt:
        print(prompt)
    else:
        print(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
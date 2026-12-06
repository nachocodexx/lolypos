# Teotl Execution Queue (`.specs/NEXT.md`)
_Auto-generated at 2026-12-06 02:52 UTC by `make teotl-next` • 49/60 active stories DONE (7 deferred)_

## 1. Auto-Closable (`BUILT` + `hitl = false` -> Flip to `DONE`)
- _None_

## 2. Waiting on Manual Sign-Off (`BUILT` + `hitl = true`)
- **INV-02**: In-app inventory alert delivery _(epic-inventory-reorder-alerts)_
- **INV-04**: Push and device verification _(epic-inventory-reorder-alerts)_  — `.specs/initiative-notifications-platform/epic-inventory-reorder-alerts/story-inv-04-plan.md`
- **INV-06**: Distinct zero-stock escalation and second push _(epic-inventory-reorder-alerts)_  — `.specs/initiative-notifications-platform/epic-inventory-reorder-alerts/story-inv-06-plan.md`
- **NOTIF-12**: Owner notices for worker shift open and close _(epic-notification-expansion)_  — `.specs/initiative-notifications-platform/epic-notification-expansion/story-notif-12-plan.md`
- **NOTIF-15**: Price-change notices for all workers _(epic-notification-expansion)_  — `.specs/initiative-notifications-platform/epic-notification-expansion/story-notif-15-plan.md`
- **NOTIF-16**: Store general announcements _(epic-notification-expansion)_  — `.specs/initiative-notifications-platform/epic-notification-expansion/story-notif-16-plan.md`
- **NOTIF-17**: App update notices _(epic-notification-expansion)_  — `.specs/initiative-notifications-platform/epic-notification-expansion/story-notif-17-plan.md`

## 3. Ready to Build Now (`APPROVED` + Dependencies Met)
- **NOTIF-21**: Owner security notices for staff access changes _(epic-notification-expansion)_  — `.specs/initiative-notifications-platform/epic-notification-expansion/story-notif-21-plan.md`

## 4. Ready to Approve (`DRAFT` + Dependencies Met -> `product-owner`)
- **NOTIF-14**: Worker stock alert delivery _(epic-notification-expansion)_

## 5. Blocked (`after` Dependencies Pending)
- **NOTIF-13**: Worker shift-ending reminder _(epic-notification-expansion)_  — _waiting on: NOTIF-12_
- **NOTIF-22**: Cash difference notice on shift close _(epic-notification-expansion)_  — _waiting on: NOTIF-12_

## 6. Deferred
- **DOC-02**: Editorial meanings and invariants _(epic-domain-reference)_
- **DOC-03**: Relationship diagrams and source links _(epic-domain-reference)_
- **DOC-04**: Separate older mixed reference _(epic-domain-reference)_
- **DOC-05**: Bilingual publication architecture decision _(epic-publication)_
- **DOC-06**: Language navigation and link verification _(epic-publication)_
- **DOC-07**: Coverage and dual-build CI gate _(epic-publication)_
- **NOTIF-23**: Marked test-notice cleanup _(epic-notification-expansion)_

## Recommended Next Codex Command
```text
# Step 1 — Developer (fresh session on `gpt-6.2-sol` / `medium`):
Spawn `developer` (`gpt-6.2-sol` / `medium`) to implement `NOTIF-21` according to its approved story plan in `.specs/initiative-notifications-platform/epic-notification-expansion/story-notif-21-plan.md` (and `.factory/runs/NOTIF-21-qa.md` if present).
- Do NOT spawn `tester` inside this session; write changed file paths to `.factory/runs/{sid}-dev.md` and stop.

# Step 2 — Tester (separate fresh session on `gpt-6-luna` / `low`):
Spawn `tester` (`gpt-6-luna` / `low`) to verify `NOTIF-21` using `.factory/runs/NOTIF-21-dev.md`.
- Run ONLY targeted `pytest` (`-q --tb=short`) and `ruff check` on changed files.
- Save structured PASS/FAIL findings to `.factory/runs/NOTIF-21-qa.md`. If PASS, mark `NOTIF-21` as `BUILT` across boards/plans and run `make teotl-next`.
```

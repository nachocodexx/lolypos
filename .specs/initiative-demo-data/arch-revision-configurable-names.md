# Architecture revision: configurable names for demo records

Status: BUILT in DEMO-02 on 2026-11-28, pending authenticated Compose and phone review. Supersedes the name-format portion of [friendly identifiers](arch-revision-friendly-identifiers.md) after the user selected an unbracketed default and requested a configurable format for generated elements. The name-or-ID and live-worker identity contracts remain. Implementation: DEMO-02 naming and selection follow-up. Sources: [initiative](initiative-demo-data.md), current `seed_store.sh`, `demo_ux22.py`, and store/staff API schemas.

## Decision and examples

Use **two independent inputs**: `--prefix` supplies a global value, and `--name-format` chooses where it appears around each generated display name. The default prefix is `DEMO`; the default format is `{prefix}:{name}`. Thus, with no square brackets:

| Prefix | Format | Base name | Stored display name |
| --- | --- | --- | --- |
| `DEMO` (default) | `{prefix}:{name}` (default) | `Tiendita Norte` | `DEMO:Tiendita Norte` |
| `QA` | `{prefix}:{name}` | `Tiendita Norte` | `QA:Tiendita Norte` |
| `QA` | `[{prefix}] {name}` | `Tiendita Norte` | `[QA] Tiendita Norte` |
| `QA` | `{name} ({prefix})` | `Tiendita Norte` | `Tiendita Norte (QA)` |
| `QA` | `{name}` | `Tiendita Norte` | `Tiendita Norte` |

The same display template applies to **new store and catalog** display names: brands, categories, products, and variants. [ASSUMPTION] “elements” means these records; existing records keep their stored names. A worker's personal display name stays exactly as chosen in `--worker-name`, because the API stores first and last names separately. For a selected existing record, `--store-name` and `--worker-name` mean its exact **stored** display name, such as `DEMO:Tiendita Norte` and `Ana Ruiz`. This removes the need to remember IDs while avoiding a second interpretation of an input during lookup. `--worker-username` remains an exact login handle; the display template is not applied to it. If no login username is supplied, generate one from the prefix, worker base name, and a run-specific suffix. SKUs remain valid and unique through their existing generator, independent of the display template.

Wrapper usage:

```sh
# Preview, then create with the new defaults: DEMO:<name>.
./lolypos/seed_store.sh --fresh 2026-11-27 demo-01 \
  --store-name "Tiendita Norte" --worker-name "Ana Ruiz"
DRY_RUN=0 ./lolypos/seed_store.sh --fresh 2026-11-27 demo-01 \
  --store-name "Tiendita Norte" --worker-name "Ana Ruiz"

# Change the prefix and layout for a different fresh store.
./lolypos/seed_store.sh --fresh 2026-11-26 qa-01 \
  --prefix QA --name-format '[{prefix}] {name}' \
  --store-name "Tiendita Sur" --worker-name "Luis Mora"

# Reuse by exact displayed names or by the UUIDs printed in the manifest.
./lolypos/seed_store.sh --shift-date 2026-11-25 --run-id demo-02 \
  --store-name "DEMO:Tiendita Norte" --worker-name "Ana Ruiz"
./lolypos/seed_store.sh STORE_UUID WORKER_UUID 2026-11-25 demo-02
```

If `--store-name` is omitted on a fresh run, use the run ID as its base name, giving `DEMO:demo-01` by default. If `--worker-name` is omitted, keep `Demo Worker` as the personal name. [ASSUMPTION] The new default changes **future** generated store/catalog names; no existing `[UX-DEMO:...]` store, worker, or catalog record is renamed. Name/ID resolution must continue to accept those older records. Generated brand/category/product base names must not contain an old baked-in `Demo` marker before the template is applied. The manifest records base/rendered store and catalog names, chosen worker name, prefix, format, username, and actual IDs. A fresh dry run shows rendered names but marks IDs as projected.

## Requirements

- **R1** (initiative R17/R21): Accept `--prefix` and `--name-format` for a fresh UX-22 run; default to `DEMO` and `{prefix}:{name}` without brackets. Render the format consistently for all newly created store/catalog display names.
- **R2** (initiative R17/R20): Accept chosen store and worker base names and an optional exact worker login username; show every rendered name before writes and in the final manifest.
- **R3** (initiative R19): Reuse a store and worker by exact stored name, UUID, or matching name plus UUID. Resolve to UUIDs before any catalog, stock, or historical writes; duplicate names fail rather than choosing the first.
- **R4** (initiative R18): Live shift authentication remains bound to the resolved worker's canonical username and UUID, independent of the display format.

## Constraints

- **C1** (initiative C14/C17): A format contains exactly one `{name}` and at most one `{prefix}`; no other placeholders, attribute access, conversions, or evaluated expressions. Validate the rendered string against each API's length/character rules and reject empty or colliding names before writes. [ASSUMPTION] Ordinary punctuation, spaces, and accents are allowed in display names if the API accepts them; usernames and SKUs have separate validation.
- **C2** (initiative C8/C16): Local-only MongoDB target, owner-accessible active store, matching local store document, active worker membership, nonoverlapping past window, and unique selector resolution remain mandatory. The old `[UX-DEMO:` text is no longer a safety test because the user may choose `DEMO:` or another format.
- **C3** (initiative C15): Formatting never mutates existing names or changes UUID references. The worker's authenticated profile must equal the resolved worker UUID before opening a live shift. No credentials or tokens in preview/manifest.

## Resolution and failure flow

1. Parse fresh versus reuse. In **fresh** mode, treat `--store-name` as a base name and render the chosen template once for each generated store/catalog record; store `--worker-name` as the worker's personal first/last name. In **reuse** mode, treat name inputs literally as stored names and never render them again. The wrapper and Python CLI must expose this distinction in `--help`.
2. Validate prefix/template syntax before API writes. Reject a format without `{name}`, unknown placeholders, unmatched braces, empty rendered names, API-invalid lengths/characters, and duplicate rendered names within the relevant store/owner scope. Sequential preflight catches ordinary collisions; [ASSUMPTION] concurrent same-name fixture runs need a server-side uniqueness rule if they become supported.
3. Resolve an existing store from the authenticated owner's `GET /stores`, then verify its UUID and status in local MongoDB and active owner membership. Resolve worker from that store's staff list, requiring active `WORKER` membership and a local profile. If a name yields zero/multiple records or conflicts with a supplied UUID, fail before writes and show candidate names/IDs without secrets. An explicitly selected local store such as `tiendita` remains usable by exact name or UUID; no prefix is required for it.
4. Keep the resolved UUIDs for every sale, shift, inventory event, and report. Before opening a live shift, sign in using the selected staff record's canonical username and compare `/profile/me.id` with the resolved worker UUID. Preserve the historical report and return a clear partial live status on failure.

## External reference comparison

Latency and operational judgments below are design inferences from the official references and inspected LolyPos code, not measured benchmarks.

| Reference architecture | Latency | Fault tolerance | Complexity | Operations |
| --- | --- | --- | --- | --- |
| [Kubernetes names, UIDs, and generated prefixes](https://kubernetes.io/docs/concepts/overview/working-with-objects/names/) | Name generation/lookup is cheap relative to creation; direct UID lookup is simpler. | A stable UID distinguishes objects even when names are reused; generation can still collide, so LolyPos must check rendered names. | One prefix-plus-name convention is simple; arbitrary display templates require validation. | Human names improve review while manifests keep UUIDs for precise reuse. |
| [Django natural keys](https://docs.djangoproject.com/en/5.2/topics/serialization/#natural-keys) | Natural-name resolution adds a lookup before writes. | A name only works as a key if it uniquely identifies the record; ambiguous worker display names must fail. | Name-or-ID selection adds a resolver, while persisted relations still use IDs. | Operators can use readable names and fall back to UUIDs when names collide or change. |
| **LolyPos validated display template (recommended)** | Template rendering is local; existing owner/store and staff reads dominate added latency. | Rejects invalid/duplicate output before writes and checks identity before live shift; historical report remains available after live failure. | One safe two-token renderer shared across generated display names; no new backend endpoint or identity write path. | Default is `DEMO:<name>`; a user can change both prefix and layout without renaming earlier data. |

## Boundaries

- This architecture pass edits only `.specs/`; it does not make the proposed flags runnable, change tickets, rename existing stores/workers, or write demo data.
- Name formatting applies to newly generated store/catalog display names. It does not alter worker personal names, login credentials, SKU syntax, IDs, database names, or records reused from an existing catalog.
- Local disposable-stack checks and owner/store/worker validation remain. A configurable name format is not permission to target a remote or production database.

## Done when

- With no prefix/format options, a fresh store named `Tiendita Norte` and generated catalog display names render as `DEMO:<base name>` with no square brackets; the worker keeps the chosen name `Ana Ruiz`. The default unnamed fresh store renders `DEMO:<run-id>`.
- `--prefix QA --name-format '[{prefix}] {name}'` renders new store, brand, category, product, and variant display names with `[QA] `; another valid template such as `{name} ({prefix})` renders exactly as previewed. The worker keeps the chosen personal name.
- Invalid or colliding templates/names fail before API writes. A second fresh run never silently reuses a same-name store; a new run ID alone does not bypass a name collision.
- A subsequent run can select the stored `DEMO:Tiendita Norte` and worker `Ana Ruiz` by exact names or select their manifest UUIDs; matching name+UUID inputs pass, conflicting or ambiguous inputs fail. Older `[UX-DEMO:...]` and explicit unmarked local stores remain selectable by their actual names/IDs.
- All persisted records use resolved UUIDs, and a worker sign-in mismatch leaves the verified historical report available with an actionable partial live-shift result.

## Open questions

1. [ASSUMPTION] Keep worker personal names exactly as typed; apply the display format to stores and catalog elements, including variants. If the worker name should also be formatted, the API's first/last-name mapping needs a separate explicit rule.
2. [ASSUMPTION] `--prefix` always defaults to `DEMO`. A custom `{name}`-only format intentionally omits it from display names; the prefix still contributes to generated worker usernames, while SKUs follow their separate uniqueness rule.
3. [ASSUMPTION] The API's actual display-name length and character limits are checked during implementation; no unverified fixed limit is imposed in this spec.

## Implementation and review

DEMO-02 now includes the safe template, `DEMO:<name>` default, name-or-ID reuse, explicit credential fallback, and resolved-worker live identity binding. The [build plan](epic-shift-demo-fixture/story-demo-02-naming-plan.md) records focused tests. Authenticated Compose and human phone review remain HITL before user DONE sign-off.

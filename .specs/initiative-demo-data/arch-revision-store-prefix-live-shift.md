# Architecture revision: named fresh stores and clear live-shift identity

Status: SUPERSEDED on 2026-11-28 by the user's clarified request for chosen store/worker names, global prefix, and name-or-ID reuse. See [the current friendly-identifiers proposal](arch-revision-friendly-identifiers.md). This document preserves the earlier narrower decision and live-shift diagnosis; it changed specifications only.

## Current behavior

`seed_store.sh --fresh PAST_DATE RUN_ID` passes no store ID. `run_ux22` creates a store named `[UX-DEMO:RUN_ID]` and rejects a supplied store whose name lacks `[UX-DEMO:`. A different run ID already creates a different fresh store, but the names have no human label for comparing scenarios. The fresh preview prints synthetic IDs; the real run's manifest contains the created IDs. There is no prefix parameter today.

After a historical shift and report are committed, `run_ux22` tries to reuse or open a current shift for the resolved worker. It chooses `LOLYPOS_DEMO_WORKER_USERNAME` before the selected/provisioned worker's username, then signs in with `LOLYPOS_DEMO_WORKER_PASSWORD`. `live_shift` compares `/profile/me.id` with the worker ID assigned to the historical fixture. If they differ, it returns `unavailable` without opening a shift. A stale username from another run can trigger this for a freshly created worker. The outer result is `partial_live_shift`; the closed history and report may still be valid. The wording `does not match --worker-id` is misleading when the worker was provisioned without that flag.

## Requirements

- **R1** (initiative R17): Offer an optional human label for a newly created store while retaining a unique run ID and the demo-store marker. The planned and actual store names are visible before and after creation.
- **R2** (initiative R18): Bind live-shift sign-in to the worker selected or created for this run, and explain any identity mismatch without implying that the historical report failed.

## Constraints

- **C1** (initiative C14): A label never changes an existing store, bypasses the dedicated demo-store guard, or weakens local database and owner-access checks.
- **C2** (initiative C15): Only the authenticated selected worker may open a live shift; never substitute an owner or another worker. Do not place passwords, access tokens, or temporal secrets in the manifest.

## Recommended interface and flow

[ASSUMPTION] Treat “store prefix” as a readable label **inside** the existing demo marker, not as a replacement for it. Add `--store-prefix tiendita` for the `ux22` fresh-store path. Name the result `[UX-DEMO:tiendita:demo-first-01]` when the run ID is `demo-first-01`. Without the flag, keep `[UX-DEMO:demo-first-01]`. This preserves existing commands and allows multiple clearly named fresh stores. The run ID remains required and unique; a new prefix with a reused run ID does not permit another historical fixture.

Expose the same flag in `seed_store.sh` as an optional suffix for `--fresh`, for example:

```sh
./lolypos/seed_store.sh --fresh 2026-11-27 demo-first-01 --store-prefix tiendita
DRY_RUN=0 ./lolypos/seed_store.sh --fresh 2026-11-27 demo-first-01 --store-prefix tiendita
```

The CLI forms one canonical name before any API write. Validate the label as 1–24 ASCII letters, digits, `_`, or `-`; reject spaces, brackets, colons, empty values, and a label used with `--store-id`. [ASSUMPTION] Keep the total generated name under 80 characters; confirm any actual API/domain limit during implementation. Use the canonical name for the collision check, dry-run `store_name`, `POST /stores`, and the final manifest. Dry-run IDs stay clearly marked as projected; only the actual run returns reusable IDs. The existing demo-store owner/worker and local database checks remain.

For live shifts, use the username returned for the resolved worker by the staff API (or the newly provisioned worker response). The password still comes from `LOLYPOS_DEMO_WORKER_PASSWORD`. [ASSUMPTION] Deprecate the username override in this path; do not let a leftover `LOLYPOS_DEMO_WORKER_USERNAME` select a different account. Verify `/profile/me.id == resolved worker_id` before `POST /shifts/open`. If sign-in fails or the IDs differ, return `partial_live_shift` with an actionable, secret-free reason naming the **selected worker**, the attempted username, and the authenticated profile ID when available. Keep `report_id` and the historical shift ID in that result. Do not repeat the committed fixture to repair the live shift. An already open shift is reusable only when its worker ID matches.

## External reference comparison

The latency and operational judgments are design inferences from these official references and the local code; they are not measured benchmarks.

| Reference or approach | Latency | Fault tolerance | Complexity | Operations |
| --- | --- | --- | --- | --- |
| [Laravel seeders and factories](https://laravel.com/framework/docs/12.x/seeding) | One seeder invocation can create a named set quickly; similar to the proposed CLI flag. | Seed classes may compose, but relationships and external identity still need explicit verification in LolyPos. | A parameterized seeder is simple, but a LolyPos rewrite would duplicate existing API/domain rules. | Laravel also documents `migrate:fresh --seed`, which drops tables; the LolyPos demo must retain its bounded, non-wiping path. |
| [Django named fixtures](https://docs.djangoproject.com/en/5.2/topics/db/fixtures/) | Loading a named serialized fixture is quick. | A fixture label aids discovery, but it does not prove that the authenticated worker equals the selected worker; raw fixture loading can bypass normal model behavior. | Static files are easy to reuse but awkward for run-specific store IDs, generated catalog, and Xolo staff. | Fixture names can be namespaced; that supports a readable label but requires care with duplicate names and reload behavior. |
| **LolyPos API setup plus guarded history (recommended)** | Name validation and one worker-ID comparison add negligible local work; no new network round trip is required beyond existing sign-in. | Canonical demo names avoid accidental reuse; worker-ID comparison prevents a current shift under the wrong account; historical results survive a live-shift failure. | One CLI flag, wrapper parsing, and credential precedence change; existing API and transaction stay. | The manifest shows one store label, actual IDs, and a clear partial status; no extra service or cleanup mechanism. |

## Boundaries

- This proposal does not authorize application code edits, ticket status changes, renaming `tiendita`, or relaxing the existing-store demo-name check. Supporting arbitrary existing stores is a separate decision.
- The prefix is a store-name label, not a database name, SKU prefix, worker username, or security credential.
- A failed live-shift sign-in does not undo or invalidate an already verified historical shift/report. Opening today's shift remains subject to schedule and authorization rules.

## Done when

- Old `--fresh DATE RUN_ID` commands still create `[UX-DEMO:RUN_ID]`; the new flag creates `[UX-DEMO:PREFIX:RUN_ID]` through the API and records the same name in preview and final manifest.
- Two fresh runs with different IDs and prefixes yield distinct store IDs and readable names. An invalid label, a duplicate run/name, or a prefix with `--store-id` fails before store creation.
- Reusing a generated store by its actual manifest ID still passes the demo-store guard. The historical report remains linked to that store and worker.
- A fresh run with a stale `LOLYPOS_DEMO_WORKER_USERNAME` signs in as its newly provisioned worker when the correct password is supplied, or returns a clear partial live-shift result without opening under the stale account.
- An existing selected worker with matching credentials opens or reuses that worker's shift; wrong credentials or a different authenticated profile leave the historical report intact and describe the expected and actual identities without secrets.

## Open questions

1. [ASSUMPTION] Does “prefix” mean a label inside `[UX-DEMO:...]`, as recommended, or should the generated store name literally begin with custom text? The latter needs a separate change to the demo-store guard and reuse contract.
2. [ASSUMPTION] Is 24 characters sufficient for the label, and should the CLI preserve letter case or normalize to lowercase? Recommend lowercase in the canonical name for predictable collision checks.

# Architecture revision: chosen names, global prefix, and name-or-ID selection

Status: PARTIALLY SUPERSEDED on 2026-11-28. The user chose a configurable name format with default `DEMO:{name}` output; see the [current naming revision](arch-revision-configurable-names.md) for the exact default, template rules, and examples. The name-or-ID and live-worker identity findings here remain source context. The earlier [store-prefix proposal](arch-revision-store-prefix-live-shift.md) is also superseded. This document changed specifications only.

## Current system and decision

The store API creates a store from a `name` and returns its UUID. `GET /stores` lists stores accessible to the signed-in owner. The staff API accepts `first_name`, `last_name`, and `username`; `GET /stores/{id}/staff` returns these plus `user_profile_id`, role, and status. No examined API schema guarantees unique store display names or unique worker first/last names. The current fixture accepts UUIDs only for reuse and requires an existing store name to start `[UX-DEMO:`. Its fresh path generates `[UX-DEMO:RUN_ID]` and `Demo Worker`, with a generated username. [ASSUMPTION] The local owner/test environment may contain an explicitly selected store such as `tiendita` without that marker.

Recommend **friendly names for input, resolved UUIDs for all writes and manifest links**. This follows the useful separation between a human name and a stable object ID. Exact name lookup is allowed only when it resolves to one active, owner-accessible store or one active worker in that store; duplicate names cause an error with the matching IDs, never a silent first choice. If both name and ID are supplied, they must identify the same record.

## Requirements

- **R1** (initiative R17/R20): A fresh run can choose a store display name, worker display name, optional exact login username, and optional global prefix while retaining old commands and a unique run ID.
- **R2** (initiative R19): An existing store can be selected by name or UUID and a worker by display name, login username, or UUID; multiple forms may be supplied as a cross-check. The selectors resolve to UUIDs before catalog, stock, or history writes.
- **R3** (initiative R20): Preview and final manifest show the requested names, actual stored names, generated worker username, resolved UUIDs, and selection source (`created`, `name`, or `id`). The fresh preview labels projected IDs; only actual IDs are reusable.
- **R4** (initiative R18): Current-shift sign-in uses the resolved worker's username and checks `/profile/me.id` against that UUID before opening; a mismatch is a clear partial live-shift result, leaving historical results intact.

## Constraints

- **C1** (initiative C14): A global prefix affects generated demo names only; it never renames an existing store, worker, or catalog record. Keep fresh stores recognizable as demo stores and reject collisions before creation.
- **C2** (initiative C16): Name and username lookup is scoped by the authenticated owner and selected store, compares normalized full names or exact usernames, rejects zero or multiple matches, and rechecks the resolved IDs before writes. No global first-record lookup.
- **C3** (initiative C15): The chosen worker's UUID is authoritative for sales, historical shift, and any live shift. Never log credentials or silently sign in as a different user.

## Proposed command contract

Keep the existing positional `seed_store.sh STORE_UUID WORKER_UUID DATE RUN_ID` and `--fresh DATE RUN_ID` forms. Add named options to the wrapper and Python CLI. [ASSUMPTION] `--prefix` means one global, human-readable namespace for **newly generated** names, not a database name or an authorization bypass.

```sh
# Create a fresh store and worker; preview, then actual run.
./lolypos/seed_store.sh --fresh 2026-11-27 demo-qa-01 \
  --prefix qa --store-name "Tiendita Norte" --worker-name "Ana Ruiz" \
  --worker-username ana_qa
DRY_RUN=0 ./lolypos/seed_store.sh --fresh 2026-11-27 demo-qa-01 \
  --prefix qa --store-name "Tiendita Norte" --worker-name "Ana Ruiz" \
  --worker-username ana_qa

# Reuse by names in that namespace, with a new run ID and nonoverlapping date.
./lolypos/seed_store.sh --shift-date 2026-11-26 --run-id demo-qa-02 \
  --prefix qa --store-name "Tiendita Norte" --worker-name "Ana Ruiz"

# Existing UUIDs remain valid; name flags can be added to check them.
./lolypos/seed_store.sh STORE_UUID WORKER_UUID 2026-11-26 demo-qa-02
./lolypos/seed_store.sh --shift-date 2026-11-26 --run-id demo-qa-02 \
  --store-id STORE_UUID --store-name "Tiendita Norte" \
  --worker-id WORKER_UUID --worker-name "Ana Ruiz" --prefix qa
```

For the fresh example, [ASSUMPTION] store the display name as `[UX-DEMO:qa] Tiendita Norte`, with `qa` as the global namespace. Store `first_name = Ana`, `last_name = Ruiz`; use `--worker-username ana_qa` as the exact login handle when supplied. Otherwise generate a unique login username from prefix, worker name, and run ID (for example `qa_ana_ruiz_<short-suffix>`). Show the **actual API-returned username** in the manifest. New brand, category, and product names receive the same `qa` marker; SKUs remain unique and valid. User-chosen worker first/last names stay readable and are not silently replaced by `Demo Worker`. Without new flags, preserve the existing `[UX-DEMO:RUN_ID]` store and generated worker behavior. [ASSUMPTION] Require at least two nonblank words in `--worker-name`, split before the final word for the API's first/last fields, and keep the combined display string exact in output.

For reuse, `--store-name "Tiendita Norte" --prefix qa` constructs or matches the qualified demo name. An unqualified name may resolve only if it uniquely identifies one active owner-accessible store. An explicit local store such as `tiendita` can be selected by exact name or UUID after owner, worker, database, status, and nonoverlapping-window checks; the old `[UX-DEMO:` name guard applies to **auto-created** stores, not an explicitly selected local test store. This is a requested relaxation of the earlier `[ASSUMPTION]` in initiative C8, not a change to local-only operation. The worker-name lookup compares the combined `first_name` and `last_name` among active `WORKER` staff in the resolved store; `--worker-username` compares the exact login username. If display names are duplicated, require the username or `--worker-id`; never pick one by sort order. If multiple worker selectors are supplied, require equality with the same staff record.

The global prefix does not filter existing catalog by name or rename it; the existing reuse/shortage algorithm remains. A dry run shows the resolved store and worker names/IDs, prefix, and whether each would be created or reused. Actual runs use API-created IDs as before. A second fresh run with the same qualified store name fails clearly in a sequential run, even with a new run ID; use another name or select the existing store by name/ID. [ASSUMPTION] Concurrent runs for the same owner/name are out of scope unless the store API gains an atomic uniqueness rule. A run ID remains single-use for historical fixture data.

For live shift, use the selected staff record's canonical `username` rather than a stale `LOLYPOS_DEMO_WORKER_USERNAME` override; use `LOLYPOS_DEMO_WORKER_PASSWORD` for sign-in. Compare `/profile/me.id` with the resolved `worker_id`. If credentials fail or the IDs differ, keep the verified `report_id`, return `partial_live_shift`, and say which worker was selected and which profile authenticated without printing secrets. An existing matching open shift may be reused without signing in. Do not rerun a committed run ID to repair only the live shift.

## External reference comparison

These latency and operational judgments are inferences from the official references and this repository; they are not benchmarks.

| Reference architecture | Latency | Fault tolerance | Complexity | Operations |
| --- | --- | --- | --- | --- |
| [Kubernetes names and UIDs](https://kubernetes.io/docs/concepts/overview/working-with-objects/names/) | Human name lookup adds a small local/API list step; direct UID access is fastest. | Distinct UIDs avoid confusing recreated objects with the same name. | Separating name from UID is a familiar model; LolyPos must add explicit ambiguity detection because its store names are not guaranteed unique by the examined API. | Keep names readable and IDs in manifests for precise automation. |
| [Django natural keys](https://docs.djangoproject.com/en/5.2/topics/serialization/#natural-keys) | Resolving a natural key needs a lookup; negligible beside API setup and fixture writes. | Natural keys must uniquely identify an object; duplicate worker display names cannot safely resolve. | Name-or-ID input is convenient, but an extra exact-match check is needed without a DB uniqueness constraint. | Human names ease reuse, while UUIDs remain available when names change or collide. |
| **LolyPos owner-scoped API resolution (recommended)** | One owner-store list and one selected-store staff list before existing setup; no new backend endpoint. | Rejects ambiguous/mismatched selectors and prevents a live shift under another identity; historical report survives a live failure. | Wrapper/CLI parsing, one resolver, name generation, and tests; no Xolo direct writes or new service. | Operators can use names for normal runs and manifest UUIDs for automation; prefix groups generated data. |

## Boundaries

- No source, deployment, database, or ticket edits in this architecture pass. Product Owner decides story slicing and status.
- No automatic renaming, merging, or deletion of existing stores, staff, or catalog records; no remote/production MongoDB target and no collection wipe.
- `--prefix` is a naming namespace for new records, not a credential. Existing selected stores need explicit name/ID, owner access, active worker membership, local DB match, and a nonoverlapping past shift window.
- A friendly name is not persisted as a replacement foreign key. All sales, shifts, inventory, and reports continue to reference UUIDs.

## Done when

- A fresh run with `--prefix qa --store-name "Tiendita Norte" --worker-name "Ana Ruiz" --worker-username ana_qa` creates that qualified demo store, a worker with that display and login name, and globally prefixed generated catalog records. Preview and actual manifest show names and IDs; old no-flag behavior is unchanged.
- A later run can select the created store and worker by names, by IDs, or by matching names **and** IDs. All forms resolve to the same UUIDs and linked records.
- A unique explicit local store named `tiendita` can be selected by name or ID without renaming it; wrong owner, database, status, worker membership, or overlapping window still fail before historical writes.
- Duplicate store names or duplicate worker display names fail with an ambiguity message and suggest the relevant UUID or worker username; mismatched name/username/ID inputs fail. No write occurs after a failed resolution.
- Fresh-name collisions, invalid prefix/name characters, and reused run IDs fail clearly. A second fresh command never silently reuses or overwrites the first store.
- A stale worker username environment value cannot open a live shift for a different profile. A matching worker session opens/reuses the shift; a mismatch reports a partial live result with the verified historical report intact.

## Open questions

1. [ASSUMPTION] The composed store name `[UX-DEMO:qa] Tiendita Norte` is acceptable even though the user chooses `Tiendita Norte` as its human part. If the full stored name must be exactly `Tiendita Norte`, the fresh-store marker and local reuse guard need a different persistent ownership signal.
2. [ASSUMPTION] `--prefix` applies to generated catalog names and generated worker login usernames. An explicit `--worker-username` is the exact login handle and is not silently prefixed; the chosen worker display name remains exact.
3. [ASSUMPTION] Name matching collapses repeated spaces and ignores letter case, but refuses duplicate matches; names are resolved within the signed-in owner's stores and then within one store's staff.

## Product Owner handoff

Recommend two sequential stories: **friendly creation** (store/worker names, global prefix, dry-run/manifest) followed by **name-or-ID reuse and live credential binding**. Both require local disposable-stack verification; the existing phone review remains HITL. No ticket has been added or changed here.

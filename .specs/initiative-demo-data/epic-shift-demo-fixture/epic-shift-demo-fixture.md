# Fast shift demo fixture

Status: DONE: DEMO-01 and DEMO-02 were marked DONE by explicit user sign-off on 2026-12-04 and 2026-11-28, respectively. DEMO-02 follows the user's same-store catalog and varied-sales request in the [architecture revision](../arch-revision-catalog.md). Automated fixture tests passed; authenticated Compose and separate phone-review evidence were not recorded at DEMO-02 sign-off. Source: [initiative](../initiative-demo-data.md). Build order: DEMO-01, then DEMO-02.

## Requirements

- **R1** (initiative R7/R9): An existing local demo store can receive an eight-hour closed shift and sales spread across that past interval from one parameterized command.
- **R2** (initiative R8): Sale payments/items, inventory events and balances, shift snapshot, and generated report reconcile with the selected store and the sale count.
- **R3** (initiative R1–R5): A later setup extension can create isolated store, staff, catalog, stock, and current open-shift review states through the API, then invoke the same fixture.
- **R4** (initiative R17–R21): A fresh UX-22 run accepts chosen store/worker names and a safe prefix/template for new display names; reuse resolves exact stored names, usernames, or UUIDs without ambiguity. Explicit credential arguments fill missing environment values, and live sign-in uses the resolved worker identity.

## Constraints

- **C1** (initiative C1/C2/C8): Direct writes are restricted to a disposable local LolyPos MongoDB and one explicitly selected demo store. DEMO-01 verifies store, worker, and variant ownership in that database; DEMO-02 adds authenticated API access validation during automatic setup.
- **C2** (initiative C5–C7): No collection wipes, remote DB writes, clock changes, or duplicate run IDs. Keep a dry-run preview and secret-free manifest.
- **C3** (initiative C3/C4): Historical fixture data is for read-model and UI review; it does not claim to exercise live checkout authorization or Xolo identity creation.
- **C4** (initiative C14–C17): New-name formatting never changes existing data, identity IDs, or local-only guards. A selector conflict fails before catalog/history writes; a live sign-in mismatch leaves the historical report with a partial result.

## Boundaries

- DEMO-01 starts with an existing demo store, active store member, and per-variant catalog item with adequate stock. It does not provision stores/staff/catalog or a current open shift.
- DEMO-02 covers automatic catalog/worker setup, a past closed shift, and a same-worker current open shift when credentials and today's schedule permit. Its phone check is HITL and does not mark UX-22 DONE automatically.
- API-paced sales, the broader full-UI profile, and production/staging fixtures are outside this epic.

## Done when

- DEMO-01 can generate and verify one past eight-hour closed report for an explicit store ID without waiting eight real hours, and its dry run makes no writes.
- DEMO-01 rejects a cross-store reference or nonlocal database and records a recoverable failure if report generation fails after the Mongo transaction.
- DEMO-02 can produce the same-store UX-22 catalog and report review set without pre-existing demo entities; a person reviews the phone screens before marking its HITL step or UX-22 DONE. A disposable Compose smoke run is still pending.
- DEMO-02 previews `DEMO:<name>` or a valid custom format for fresh store/catalog records, reuses an explicitly selected local store such as `tiendita` by name or ID, and accepts a chosen worker name/username. The manifest records resolved names and UUIDs without credentials. Authenticated Compose smoke and phone review remain pending.

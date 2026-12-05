# HARDEN-04 — Guard sale and receipt reads by store membership

Status: DONE. Product Owner review and user confirmation of the reconciled POS-09 scope completed on 2026-12-03. The user confirmed all acceptance checks are complete; Manual check (HITL): No.

## Requirements

- **R1** (POS-09; initiative R4): Sale detail, receipt, and shift-sale list reads require current active membership in the sale's or shift's actual store. Any active OWNER, MANAGER, or WORKER member may read same-store sales, including another worker's sale and a sale on a closed shift.
- **R2** (STORE-03; initiative R2/R4): Inactive-store reads remain available only to a current global OWNER member; MANAGER and WORKER access is denied. Denials disclose no protected sale, receipt, or list content.
- **R3** (initiative C3): Preserve existing authorized route paths and response shapes. The current UI contract defaults worker sale lists to the current/open shift. A notification is navigation context only: opening its sale detail performs fresh server authorization and has no active-shift prerequisite.
- **R4** (POS-09): Shift-sale list authorization uses the persisted shift store. Rows whose persisted sale store differs from that shift store are excluded so legacy inconsistent records cannot leak across store boundaries.

## Constraints

- **C1** (initiative C1): Resolve authenticated profile, current global role, membership, store status, shift store, and sale store from server-side records. Client-selected IDs and notification payloads grant no authority.
- **C2** (initiative C3): Keep existing authorized route paths and response shapes compatible; rejected or filtered records reveal no protected content.
- **C3** (confirmed interface contract): Keep the UI list default and existing notification-detail navigation behavior as documented contracts. This backend story does not prescribe a UI redesign or introduce notification production.

## Boundaries

- Backend authorization for the three existing sale read routes only.
- No UI redesign, new sales-history search, new notification production or settings, sale mutations, returns, or cancellations.

## Dependencies

- HARDEN-02 is DONE and satisfies the declared `after` dependency. HARDEN-03 is DONE and independently protects sale creation binding.

## Build plan

- Update the sale API read routes to authorize detail and receipt against the persisted sale's store, and shift-sale list against the persisted shift's store, using current active membership and the shared inactive-store policy.
- Ensure the shift-sale query constrains results to that persisted shift store and excludes legacy rows whose stored `sale.store_id` differs. Do not infer authorization from the caller's selected store or from a notification.
- Preserve existing route and success payload contracts. Return the established denied/not-found responses without sale or receipt content.

### Implementation files

- `lolypos/src/lolypos/contexts/sale/api/router.py` loads the sale or shift targeted by the route and evaluates `store:read` on its persisted store through the shared authorization adapter. A missing sale or shift returns 404. The adapter rejects missing stores and disallowed membership with a generic 403. Detail and receipt share the same authorized sale lookup.
- `lolypos/src/lolypos/contexts/sale/application/use_cases.py` passes the authorized store to the shift-list query and builds the receipt from the authorized sale. Existing use case callers can still read by sale ID or list by shift ID.
- `lolypos/src/lolypos/contexts/sale/domain/repository.py`, `lolypos/src/lolypos/contexts/sale/infrastructure/repository.py`, and `lolypos/src/lolypos/contexts/sale/infrastructure/in_memory.py` add the optional store filter to the unpaginated shift query. The HTTP route always supplies the store from the authorized shift.
- `lolypos/tests/test_sale_read_authorization.py` covers role and membership decisions, missing resources, receipt and sale response fields, and cross-store records on a shift. The test agent runs only this pytest file and Ruff on the changed Python files.

### Existing interface behavior

- The worker's current/open-shift list default remains a UI presentation rule. A request to the sale detail URL applies fresh authorization even when the caller has no open shift. The current worker-sale notification opens notice detail and supplies no direct sale destination.

## Done when

- HTTP tests cover all three routes and show that active members in each role can read same-store sales. Worker coverage includes another worker's sale and a sale from a closed shift.
- HTTP tests show that cross-store, revoked-membership, and missing-resource requests disclose no protected content, only current global owner members can read inactive stores, and legacy mismatched rows are excluded from shift lists.
- Authorized routes preserve their response contracts. An eligible notification link can open same-store sale detail after a fresh server check, including when the worker has no open shift. The worker list continues to default to the current/open shift.

## Review outcome

- Dependency HARDEN-02 is DONE. Confirmed domain rules POS-09 and STORE-03 support the acceptance scope; no flagged policy remains open for this story.
- The formerly disputed worker scope is resolved: active membership grants backend access to all sales in that store. The current/open-shift UI list default remains a client presentation contract and does not narrow backend authorization.
- Authorized notification navigation reuses the existing detail flow. It does not itself authorize a sale; the detail request must freshly pass the same store membership and store-status checks, with no open-shift requirement.
- The shift-sale list must scope on the persisted shift store and filter inconsistent legacy sale-store rows.

## Implementation walkthrough

- Sale detail and receipt share a lookup that authorizes `store:read` against the loaded sale's store. The shared adapter resolves current global role, active membership, and store status. The receipt is assembled from the authorized sale. Missing sales and shifts return 404, and failed store authorization returns a generic 403.
- The shift-sale list loads and authorizes the shift's persisted store, then queries by both shift ID and store ID. The MongoDB and in-memory repositories apply the same filter. The list remains an unpaginated array and other repository callers can still query by shift ID alone.
- The current/open-shift UI list default remains part of the approved client contract. Sale-detail authorization runs on every request and accepts an eligible member without an open shift. Existing worker-sale notifications open notice detail. The sale-link authorization contract was verified by reusing a sale URL before and after membership revocation.

## Verification

- `poetry run pytest tests/test_sale_read_authorization.py -q --tb=short -o addopts=''` passed all 12 tests against a disposable MongoDB replica set, with no skips. The tests verify response compatibility, all three roles, a worker reading another worker's closed-shift sale, revocation, stale assignments, inactive stores, missing or orphaned resources, and filtering legacy cross-store rows.
- Ruff passed on the five changed sale modules and the targeted test file. Verification was scoped to that pytest file and the changed Python files.

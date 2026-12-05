# HARDEN-02 — Enforce inactive-store access

Status: DONE by user authorization on 2026-12-03. Product-owner review completed 2026-12-02 against confirmed STORE-03, initiative R2/C1/C3, and the HARDEN-02 ticket. HARDEN-01 is DONE and satisfies the declared dependency. Existing build and verification evidence is retained below.

## Requirements

- **R1** (STORE-03; initiative R2): For a store whose status is not `ACTIVE`, reject operational writes for every role.
- **R2** (STORE-03; initiative R2): Permit read-only access only to a global `OWNER`; deny access to global `MANAGER` and `WORKER` users, including hiding inactive stores from their store access/list surfaces.
- **R3** (STORE-03; initiative R2): Apply the same status and role policy to store-scoped authorization paths, including notification scope.

## Constraints

- **C1** (initiative C1): Resolve store status, global role, and active membership from server-side records on each request; neither client store IDs nor `StoreUser.role` grant access.
- **C2** (initiative C3): Preserve authorized route paths and response shapes; denied requests disclose no protected store data.
- Keep the existing authorized owner reactivation lifecycle available as a distinct lifecycle operation. Reactivation changes the store back to active; it is not an operational write performed while the store remains inactive.

## Boundaries

- No changes to application source as part of this approval artifact.
- No change to global role authority, staff provisioning, sale/shift validation, or sale-read policy beyond applying this store-status gate consistently.
- No new store lifecycle actions or client-side access policy.

## Done when

- Tests show `ACTIVE` stores retain current authorized behavior.
- For each non-active status, tests show operational writes are denied to owner, manager, and worker callers; global owners can read; managers and workers cannot read or obtain the store through access/list or notification scope paths.
- Tests prove an owner can still use the existing authorized reactivation path and that normal access resumes only after status becomes `ACTIVE`.
- Direct API tests verify denied responses do not expose protected store content and existing authorized response contracts remain compatible.

## Implementation plan

- Centralize the status check in `api/guards.py`. Path-, body-, and resource-ID-based routes use current store state and the authenticated profile. Existing ACL checks still apply where the route already requires them.
- Apply the check in the store, catalog, inventory, promotion, shift, sale, and notification routers. Keep the existing reactivation path and store list shape. Check the actual store on resource-ID routes, including historical sales where the shift and sale stores can differ.
- Add Mongo-backed HTTP coverage in `tests/test_inactive_store_access.py` for all roles, owner reactivation, membership revocation, notification scopes, and operational mutations. Run existing store and operational route suites to check response compatibility.

## Implementation walkthrough

- `api/guards.py` checks the current store status before store, shift, and sale operations. Access to an inactive store requires a global owner with a matching active assignment and a read or reactivation request. The guards distinguish the request's actual operation from its ACL grant because some write routes use a read grant on active stores.
- `shared/domain/authorization.py` defines the permitted inactive-store actions. The local authorization adapter in `shared/infrastructure/authorization/default_service.py` checks status, global role, and current membership before evaluating an external policy. Reactivation and read-only SKU generation reuse the existing Xolo grants.
- `contexts/store/api/router.py` filters the store list and uses the owner reactivation action on the existing route. Repeat deactivation by an owner still returns HTTP 422 before a write runs. Both direct and selected-store notification requests follow the store policy. Selected-store requests use the check in `contexts/notification/api/personal_router.py`.
- The catalog, inventory, promotion, shift, sale, customer, and expense routers apply the check to their store-scoped requests. Catalog records addressed by ID use their persisted store. Sale, customer payment, and expense writes also check the store of any separately linked shift. Sale detail, receipt, and shift-sale reads apply the inactive-store rule to the persisted store, including legacy rows whose sale and shift differ.
- `contexts/analytics/application/use_cases.py` scopes the shift lookup and all three sale aggregates to the authorized store. A shift from a different store returns the existing shift-not-found response. Previously persisted report snapshots retain their recorded totals.
- [ASSUMPTION] The gate covers authenticated store requests. Background maintenance retains its existing behavior. Historical sale reads with an absent store record retain their existing fallback. HARDEN-03 and HARDEN-04 govern active-store sale binding and read permissions.

## Verification

- The tester passed 30 targeted checks in `tests/test_inactive_store_access.py` and `tests/use_cases/test_role_authorization.py`. MongoDB tests verify inactive write denial, protected data and list filtering, store and notification reads, sale and catalog scope, revoked and stale assignments, linked shifts, and access after reactivation. Unit tests verify role and action decisions and the existing external grant mapping.
- The broader suite passed 313 tests. The existing `tests/test_catalog.py::test_search_product_includes_category_path` failed because the search returned zero rows. The same failure is recorded in the [INV-03 verification](../../initiative-notifications-platform/epic-inventory-reorder-alerts/story-inv-03-plan.md). The run also reported one existing deprecation warning.
- Ruff passed on both test files. Source lint reported eight existing findings in guards and the catalog, customer, and expense routers. `git diff --check` passed and the touched Python modules parsed successfully. External grant mapping was verified with a test double.

### Focused follow-up

- The tester ran `poetry run pytest tests/test_inactive_store_access.py -q --tb=short -o addopts=''` from `lolypos/` against MongoDB. All 12 tests passed. New assertions verify that a worker's reads and store listing return after the owner reactivation endpoint succeeds, that inactive owners cannot wipe store data, and that the shift analytics route rejects a shift from a different store.
- Ruff checked only the 15 changed Python files. It reported the same eight existing source findings and no findings in the new analytics or test changes.

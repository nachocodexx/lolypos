# HARDEN-01 — Enforce global role and staff authority

Status: DONE. Build evidence is recorded below; the user has accepted HARDEN-01 for sequencing. Product-owner review was completed 2026-12-02 against [confirmed domain rules](../../domain-rules.md) and the HARDEN-01 entry in [tickets.toml](tickets.toml). Manual acceptance is not required.

## Approved scope

- Enforce `UserProfile.role` (`OWNER`, `MANAGER`, or `WORKER`) as the single role authority for permissions and store assignments across all stores. `StoreUser.role` must not override or diverge from it (AUTH-03).
- Restrict store creation, staff provisioning, and global role changes to global `OWNER` accounts. Managers may assign existing users to a store or activate/deactivate store access, but may not provision accounts or change global roles (AUTH-05, AUTH-06).
- Preserve the existing invariant that a store has one active owner (STORE-01); this story must not weaken owner assignment rules.

## Constraints and boundaries

- Resolve role and membership from authenticated server-side records; do not trust client-selected roles or store assignment role values as an authority.
- Do not invent a migration or automatic repair policy for existing divergent `StoreUser.role` records. Handle such records safely and test their behavior; any data migration or remediation policy remains a separately approved decision if implementation requires one.
- No unrelated store-status behavior, sale/shift checks, sale-read policy, notification settings, or UI redesign. HARDEN-02 through HARDEN-04 remain separate stories.

## Planned implementation and verification areas

The Developer should inspect and modify only the required authorization paths, likely including `lolypos/src/lolypos/shared/domain/authorization.py`, `lolypos/src/lolypos/api/guards.py`, `lolypos/src/lolypos/contexts/store/api/router.py`, `lolypos/src/lolypos/contexts/store/application/use_cases.py`, and `lolypos/src/lolypos/contexts/identity/api/router.py`. These are scope references from AUTH-03/05/06, not a presumption that every file requires a change.

Tests should cover owner, manager, and worker callers; multiple stores; owner-only store creation, staff provisioning, and global role changes; manager assignment and access activation/deactivation without role mutation; attempts to submit or exploit a conflicting per-store role; and existing divergent assignment records handled without granting permissions from the divergent role. Verify STORE-01's single-active-owner behavior remains intact. Do not assert an unapproved data migration strategy.

## Stage 3 execution

- Reuse the local authorization adapter in both local and Xolo modes. It requires a matching active membership and uses the profile role's allowed actions before Xolo evaluation. Catalog role-dependent reads and notification sender/audience lookups use the same authority.
- Keep existing HTTP paths and payloads. In the store router require global owner for store creation, role changes and identity removal. Managers retain scoped membership assignment and activation/deactivation. Validate existing member role and submitted assignment against the target profile in the store use cases before changing policies.
- In the store role-change use case validate all of the target's memberships and the owner invariant. Update the global role and linked memberships together with a MongoDB transaction. Preserve membership status and refuse unsafe divergent legacy assignments. Apply the existing policy lifecycle in the authorized role-change path.
- [ASSUMPTION] A role change for a multi-store staff member uses the authenticated owner of the store addressed by the existing route, and applies to that member's global profile and all of their assignments. The role change does not create a membership or transfer ownership.
- Add unit and disposable MongoDB API tests for mismatches, owner/manager/worker permissions, role changes across stores, inactive memberships, failed writes, and the owner invariant. Run targeted Ruff and existing store, identity, and notification regressions.

## Approval review

AUTH-03, AUTH-05, and AUTH-06 were confirmed in `.specs/domain-rules.md` before implementation. The acceptance checks exercise rejected permission changes and authorized manager workflows. Inactive-store rules, sale shift binding, and sale-read access remain separate stories.

## Implementation walkthrough

- `api/deps.py` wires `DefaultAuthorizationService` for both auth modes. The adapter in `shared/infrastructure/authorization/default_service.py` requires a matching active store assignment and derives allowed actions from the profile role. The Xolo policy backend can further restrict a locally allowed request. Store lookup and catalog paths apply matching-role checks. Notification sender and audience checks likewise reject mismatched store assignments.
- `contexts/store/api/router.py` guards store creation by global owner and staff provisioning, role changes, and permanent account removal by the owner-only staff action. Existing assignment, reactivation, and deactivation routes remain available to authorized managers. The store use cases validate that requested and existing assignment roles agree with the profile before policy changes. The staff provisioner passes the requested owner-approved role through to the profile.
- `ChangeStaffRoleUseCase` validates every membership and stages the replacement policies for active stores. `save_staff_role_change` in the Mongo store repository updates the profile and linked membership roles and policy IDs in one transaction, preserving membership status. Conflicting updates abort. Profile and ordinary membership saves protect the authoritative role from stale updates. The owner invariant also applies when reactivating memberships.
- No legacy role records were migrated. Divergent records fail closed. Xolo policy cleanup failures are logged, and LolyPos continues to enforce the local profile role gate. A live Xolo deployment was not exercised in this build.

## Verification

- **R1/AUTH-03/AUTH-05/AUTH-06** passed through direct endpoint tests for owners, managers, and workers, cross-store role propagation, preservation of inactive assignments, mismatched legacy rows, and owner uniqueness.
- **C1/C3** passed through server-side scope checks, a unit test proving a permissive external service cannot override an inconsistent local role, and existing store API regressions. The stale-membership integration test verifies that the profile and earlier membership updates both roll back.
- Passed 110 domain/startup, 16 store and authorization unit, and 107 targeted MongoDB tests (66 role/store/notification/inventory and 41 sales/identity). The 41-test run deselected two pre-existing identity settings assertions. Two pre-existing store provisioning unit fixtures were updated to use the staff provisioner port and now pass.
- Ruff passed on the new and updated test files and `git diff --check` passed. The developer's broader source lint reported 11 existing findings. MongoDB verification used a disposable replica set, which was removed afterward.

# NOTIF-21 review and build plan

Status: APPROVED for build. This is a single end-to-end store security notice producer story. No implementation or test results are claimed here.

## What it builds

- Publish one `security.store_access_changed` critical notice to the active owner of the affected store after a committed store-access assignment or role change.
- Use the trusted publisher with the authenticated actor as verified sender; target only active owners and keep the event scoped to the affected store.
- Deduplicate retries with the committed access-change event ID. Critical Inbox remains mandatory; Push still requires the owner's per-type Push setting and an opted-in eligible device.
- Open the authorized notice detail view. Do not create a personal/storeless copy for a staff member whose store access was revoked.

## Dependencies

- `after = NOTIF-10`; NOTIF-10 is DONE. Supporting contracts NOTIF-08, NOTIF-18, NOTIF-19, NOTIF-09, and NOTIF-20 are also DONE.
- AUTH-03/AUTH-06 and HARDEN-01 are DONE: `UserProfile.role` is authoritative; managers may manage existing store membership but cannot change global role. Global role changes affect memberships across stores and must be considered by build tracing.

## Review findings and decisions

- Reviewed against domain rules NOTIF-01 through NOTIF-10, STORE-01/02/03, AUTH-03/AUTH-06, and initiative R1/R5/R6/R8 and C1/C2/C3/C6/C7, plus the epic and architecture spine.
- The type is cataloged as `security.store_access_changed`, critical, owner-only, and preference-locked for Inbox. The Push preference remains independently user-controlled and device opt-in is required.
- A notice is emitted only after the access change commits. A failed or rolled-back write must produce no notice; retrying the same committed source event must not create a duplicate.
- Revoked staff must not receive a store-scoped notice or a storeless substitute. The actor may be shown as the verified sender, but secrets and credentials are excluded.
- STORE-01 permits one active owner per store. The ticket's “two owners” scenario means two separate stores, each with its own eligible owner, to verify tenant isolation; it does not introduce co-ownership.
- Managers and workers cannot receive this type. They remain valid actors where authorized (for example, a manager granting or revoking worker access).
- The safe destination is the existing authorized notice detail fallback; no new staff-management destination is required by this story.
- No-op role updates or rejected access changes produce no notice. Any generic system initiator must come from an already approved trusted source; this story does not add a system mutation path.

## Build scope and verification plan

Expected implementation touchpoints: the store staff membership and global role change use cases, the typed notification catalog/publisher integration, and focused store/notification tests. Exact files should be confirmed during build after tracing all committed access-change paths.

Acceptance checks:

1. Committed assignment and role changes publish to the affected store's active owner; no-op or rejected changes publish nothing.
2. A manager's authorized staff access change is represented with a verified actor; changing a global role by an unauthorized manager remains rejected.
3. A user revoked from the affected store receives no store-scoped or personal copy.
4. Retry of the same event ID does not duplicate notice or reset recipient attention/push state.
5. Owner-only audience and critical Inbox behavior are enforced; Push remains subject to its per-type switch and device opt-in.
6. Two separate stores with one owner each prove scope isolation. Store-level tests cover manager grant, revocation, retries, and authorization.
7. Tapping a notice opens authorized notice detail; missing or inaccessible details use the safe fallback.

Manual acceptance: in a disposable store, have a manager grant and revoke worker access, then verify the owner receives the critical notice and can open its detail. Verify the worker and manager receive no copy, and that an owner of a different store receives no copy. Exercise the owner Inbox locked-on state and Push switch/device opt-in behavior.

## Open decisions and assumptions

- No domain policy decision blocks approval. The exact set of committed access-change paths behind “assignment and role changes” should be confirmed during implementation by tracing the current use cases. **[ASSUMPTION]** Do not add a new mutation path to create a system sender; use only an already approved trusted source if a system-initiated event exists.
- The exact persisted event identifier and transaction boundary depend on the existing store repository implementation. **[ASSUMPTION]** Use a stable committed event/version key if available; otherwise record a narrow design decision in this plan before implementation.


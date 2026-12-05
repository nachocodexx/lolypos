# NOTIF-04 — Core backend integration verification

Status: BUILT on 2026-11-29. Source: [core epic](epic-core-notifications.md) R4/C1 and [story board](tickets.toml) NOTIF-04.

## Scope and files

- Add focused HTTP tests in `lolypos/tests/test_notifications.py`, using the existing `client`, user, store, and dedicated `lolypos_test` Mongo fixtures.
- Exercise the real notification router and persisted recipient records. Keep application API routes and payloads unchanged unless a test exposes a defect within NOTIF-04.
- No UI, Web Push, localization, or new notification types in this story. The notifications initiative has no `arch-spine.md` in the current workspace; use the approved epic and existing API contract.

## Verification contract

1. Two users and two stores: listing, counts, `seen-all`, `read-all`, and individual read affect only the authenticated recipient in the path store.
2. Authorization: a user without store access cannot list, count, or mutate that store's notifications.
3. Cutoff and late arrival: bulk actions touch only deliveries at or before the server cutoff; later deliveries remain unseen/unread. Repeating actions does not reset or broaden state.
4. Deleted destination: a saved notice remains readable and markable after its target is gone; following a missing target produces a safe unavailable response.

## Checks

- Run the focused HTTP tests against an isolated MongoDB instance. Run the nearby domain/bootstrap tests afterward.
- If the existing database integration setup is unavailable, report the limitation explicitly rather than treating a skipped test as a pass.
- Story status remains `BUILT` until user review marks it DONE.

## Build result

- Added `lolypos/tests/test_notifications.py` (four HTTP tests) and made no application source changes.
- Focused run: `4 passed` against a disposable MongoDB container, with `LOLYPOS_MONGODB_URI` pointed at that container and `-o addopts=''` to disable the repository-wide coverage threshold for the focused run.
- Domain/bootstrap run: `98 passed` with `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts='' -q`.
- The host command sandbox does not allow socket connections, so the focused run used a disposable container on the isolated MongoDB container's network. The container was stopped after verification.

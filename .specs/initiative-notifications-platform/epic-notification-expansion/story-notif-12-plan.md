# NOTIF-12 review plan — owner notices for worker shift open and close

Status: BUILT on 2026-12-05. Approved on 2026-12-04 after product-owner review. Manual acceptance is pending. Ticket: [NOTIF-12](tickets.toml). Sources: [notification initiative](../initiative-notifications-platform.md), [architecture spine](../arch-spine.md), and [domain rules](../../domain-rules.md).

## Scope

- Publish one owner/manager notice for each committed worker shift opening and closing, using the verified actor and stable shift ID plus event kind.
- Label system auto-close as a system action. Give each eligible recipient independent delivery state; retries must not duplicate or reset it.
- Use an authorized shift/report destination when available, with notice detail fallback. Respect store scope, type opt-outs, and exclude workers from these owner/manager notices.

## Dependencies and review

- `after = NOTIF-10`; NOTIF-10 is DONE. The inherited prerequisite `epic-core-notifications` is also DONE.
- Reviewed against POS-01 through POS-04 and NOTIF-01 through NOTIF-03. The architecture spine specifies recipients, source keys, system auto-close labeling, and authorized destination fallback. No material unresolved decision blocks approval.

## Done when

- Committed worker shift open and close each publish one owner/manager notice with verified sender and shift ID; system auto-close is labeled as system action.
- Eligible recipients receive independent delivery and can open an authorized shift/report or detail fallback.
- Failed/retried transitions do not duplicate; noncritical opt-outs and store scoping work; workers do not receive these owner/manager events.
- Automated verification covers open, manual close, system auto-close, retries, role eligibility, opt-outs, and store isolation; perform the ticket's manual check on a disposable store.

## Build plan

- **One Session.** Stage the notice in the same MongoDB write as the committed shift transition. Wire the shift repository into the HTTP open and close and scheduled auto-close flows. Keep the existing report hooks.
- Add a shift notice producer and retry it in the notification background loop. Reuse the trusted publisher and independent recipient state, and register the two types as active in Settings.
- [ASSUMPTION] Use the existing recipient-authorized notice detail for both types. It supports full Spanish copy and verified sender; the current UI destination contract only supports inventory targets.
- [ASSUMPTION] A worker shift includes a worker's shift closed by another authorized staff member. The notice names the worker and records the person who performed the closure as sender.
- Exercise the MongoDB HTTP and auto-close flows in `lolypos/tests/test_worker_shift_notifications.py`. Cover sender and copy, eligibility and preferences, failed transitions, and retry without resetting attention state.

## Implementation walkthrough

- `shift/infrastructure/repository.py` stages each notice in the MongoDB document that commits the shift. Its close write matches an open shift, so a competing close cannot replace the committed actor or notice. In `shift/application/use_cases.py`, the auto-closer skips a shift already closed by another operation and continues processing the batch.
- `notification/infrastructure/worker_shift.py` snapshots the worker, verified actor, and store labels. `notification/infrastructure/publisher.py` verifies that the notice source matches a committed transition, then applies the existing recipient, inbox, push, and deduplication rules. `notification/domain/registry.py` supplies distinct Spanish copy for system closures and shifts closed by another authorized user.
- `background/notification_push.py` retries interrupted publications. `db/__init__.py` indexes pending open and close notices, and `notification/infrastructure/preferences.py` marks both types active in Settings. A recovered publication keeps existing seen, read, and push state.
- `tests/test_worker_shift_notifications.py` covers the new flows. `tests/test_notification_publisher.py` rejects an unbacked shift notice, and `tests/use_cases/test_shift_use_cases.py` supplies the closing actor required by the existing shift API.

## Verification

- `poetry run pytest tests/test_worker_shift_notifications.py tests/test_shift.py tests/use_cases/test_shift_use_cases.py tests/test_notification_publisher.py tests/test_worker_sale_notifications.py -q --tb=short -o addopts=''` passed all 54 tests against a disposable MongoDB replica set, with no skips. Ruff passed on the 11 changed Python files.
- Independent QA passed on 2026-12-05 with 54 targeted tests, zero skips, and Ruff on all 11 changed Python files. QA used this story plan as the development record because the requested development report was absent. Findings are in the local `.factory/runs/NOTIF-12-qa.md` report.
- Manual acceptance remains open. On a disposable store, open and close a worker shift. Verify that an eligible owner or manager sees one notice for each transition and can open both notices in the inbox. Confirm automatic closure is labeled as a system action.

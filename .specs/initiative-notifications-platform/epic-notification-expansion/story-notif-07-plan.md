# NOTIF-07 build plan

Status: BUILT. NOTIF-20 is DONE by the user's sequencing instruction. Its physical desktop, Android, and iOS push checks remain pending manual verification with this script. This is one local fixture story; NOTIF-23 owns cleanup.

## Scope and files

- Add `lolypos/send_notification.sh` and `lolypos/scripts/send_notification.py`. The shell entry point runs the Python CLI from the API project. The CLI validates a local LolyPos MongoDB target, one explicit active store or personal scope, exact named recipients, registered type and parameters, bounded count/interval, and an explicit run ID. It previews by default and writes only with `--execute`.
- Extend `lolypos/src/lolypos/contexts/notification/infrastructure/publisher.py` narrowly so a trusted internal `demo-notifications` producer can exercise any registered type through the same writer. Mark fixture notices in stored metadata and visible copy. Preserve the catalog's parameter, role, sender, destination, deduplication, Inbox, Push, and device-subscription rules.
- Add `lolypos/tests/test_send_notification.py` for local-target rejection, validation, read-only preview, explicit store/personal recipients, `system.announcement` alias and derived store name, repeated/concurrent sends, priority/preference/push eligibility, and a disposable MongoDB inbox check. Existing notification and inventory tests provide regression coverage.

## Interface and decisions

- CLI accepts `--store-name` or `--store-id`, or `--scope personal`; repeated `--user`/`--user-id`; `--type` (default `test`); repeated `--param key=value`; `--run-id`; `--count` 1–20; `--interval-seconds` 0–60; `--send-push`; `--execute`. `system.announcement` maps `message` to `approved_message` and derives `store_name` from the selected store. `store_name` is also derived for any other template that uses it. Caller-supplied `store_name`, arbitrary URLs, and unregistered fields are rejected.
- [ASSUMPTION] Inventory destination types additionally require explicit `--resource-type product|variant` and `--resource-id UUID` so the trusted writer can validate a same-store target. The shift reminder similarly requires an existing same-store shift ID and only addresses the opening worker. Other types use a fixture resource keyed by run ID. This is needed to exercise typed actions without accepting a caller-supplied URL.
- [ASSUMPTION] A previously selected Push preference is preserved while Inbox is OFF, following NOTIF-20. The fixture never overrides either setting; `--send-push` requests the publisher to queue only eligible subscribed devices. A missing VAPID configuration is reported as unavailable rather than silently claiming delivery.
- Stable source event keys use run ID plus sequence. Preview shows each notice ID, render, selected recipients, per-recipient Inbox and Push outcome, and schedule without sleeping or writing. Execute sleeps only between new sequence steps. Reruns preserve existing recipient seen/read/push state.

## Verification and boundaries

- Run Python domain/bootstrap tests and connected notification/inventory plus fixture tests on disposable MongoDB. Verify shell syntax/help and real dry-run/read-only behavior. Review epic R4/C1/C2/C3/C4/C6/C7, with source/event IDs and recipient isolation.
- No arbitrary broadcast or external route, no remote/Xolo DB target, no user-sender impersonation, no producer hooks, no test-notice cleanup. NOTIF-23 later previews and removes only marked fixtures and their decisions.
- HITL after BUILT: use the script in a disposable local store and personal account to inspect inbox/detail, preference skip reports, delayed arrivals, and physical desktop/Android/iOS push. No device delivery claim from automated tests.

## Build walkthrough and verification

- `lolypos/send_notification.sh` invokes the local Python CLI; `lolypos/scripts/send_notification.py` validates the local target and exact recipients before presenting the rendered fixture, per-recipient Inbox and Push decisions, stable IDs, and schedule. `--execute` publishes each sequence through the existing catalog writer. A repeated run reuses source IDs and preserves seen, read, and push state. `lolypos/README.md` documents representative store, personal, announcement, and typed-action commands.
- `lolypos/src/lolypos/contexts/notification/infrastructure/publisher.py` admits only the trusted `demo-notifications` system producer for fixture sources, labels stored fixtures visibly, and records the marker and run ID for NOTIF-23. It keeps catalog templates, safe destinations, role checks, preference decisions, and recipient upserts in one path. `lolypos/tests/test_send_notification.py` covers CLI limits, local URI safety, exact store/user selection, preview without writes, announcement mapping, typed inventory action, isolated recipients, retry/concurrency, and push opt-outs on a disposable MongoDB replica set.
- Passed: shell syntax and `--help`; Python domain/bootstrap suite 110 tests; connected notification/inventory suite 51 tests; focused fixture suite 10 tests after final test additions. The connected suite reported one existing FastAPI 422 deprecation warning. No UI source changed.
- Self-review: R4 and C1/C2/C3/C4/C6/C7 checked against the ticket. Unknown types, extra/missing parameters, arbitrary destinations, implicit broadcasts, remote/Xolo targets, inactive or conflicting store membership, and sender impersonation are rejected. Push remains subject to Inbox, per-type Push, VAPID transport, and device subscription. Manual inbox/detail and physical-device checks remain HITL, so this story stops at BUILT.

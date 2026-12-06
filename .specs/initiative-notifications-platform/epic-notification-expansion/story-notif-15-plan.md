# NOTIF-15 plan — price-change notices for all workers

Status: BUILT on 2026-12-05. Approved on 2026-12-05. Manual acceptance remains open. Ticket: [NOTIF-15](tickets.toml). Sources: [notification initiative](../initiative-notifications-platform.md), [architecture spine](../arch-spine.md), and [domain rules](../../domain-rules.md).

## Scope

- When a variant price change is committed, publish one Info `catalog.price_changed` notice with the verified user sender and committed revision ID.
- Deliver independently to every eligible active worker, owner, and manager in that store, respecting each recipient's profile-wide Inbox setting. Info Push is off by default, but may be enabled per type and is sent only to an opted-in device.
- Tapping the notice opens the authorized product/variant or notice detail fallback. Cover direct edits and CSV imports that commit a changed price through the shared price-update use case.
- Do not publish for unchanged prices, and ensure failed or retried edits do not duplicate notices or reset recipient state. Keep delivery isolated between stores.

## Dependencies and review

- `after = NOTIF-10`; NOTIF-10 is DONE. NOTIF-20, which supplies per-type Info Push and device opt-in behavior, is also DONE. The notification core prerequisite is DONE.
- Reviewed against NOTIF-01 through NOTIF-03, NOTIF-06, NOTIF-10, NOTIF-20, and initiative R6/R8; the architecture spine defines the type, audience, committed revision key, and authorized product/variant or detail destination. INV-05's reorder threshold policy is unrelated and does not constrain price-change notices.
- Catalog API has direct price-update and variant-import entry points; the import use case reuses the price-update use case for existing variants. This gives the CSV acceptance check a defined path. No material unresolved decision blocks approval.

## Done when

- A committed variant price change publishes one Info `catalog.price_changed` notice with verified user sender and revision ID to every eligible active worker, owner, and manager in that store.
- Each recipient has independent state and profile-wide Inbox preference. Info Push defaults OFF, but may be enabled per type on an opted-in device.
- A tap opens the authorized product/variant or detail fallback.
- Failed/retried edits, CSV edits, unchanged prices, and two-store isolation are checked before user sign-off.
- Manual acceptance confirms a direct edit and an import edit each produce one useful notice for each eligible recipient, with no notice for an unchanged price and no cross-store delivery.

## Build plan

- **One Session.** Trace the committed direct and import price-change paths and stage the notification only with the committed revision so failures do not publish.
- Reuse the trusted notification publisher, registered type, recipient eligibility, per-recipient state, Inbox/Push preference checks, and existing product/variant destination authorization. Use the committed revision ID as the stable source key.
- Add focused backend coverage for direct edits, CSV edits, unchanged values, failed writes, retry deduplication, audience and preference behavior, authorized destination fallback, and two-store isolation. Perform the manual acceptance checks above on a disposable store.
- Pass the authenticated actor and active store through `catalog/api/router.py`, `catalog/application/import_export.py`, and `catalog/application/commands.py`. Have `catalog/application/use_cases.py` call a price-specific method on `catalog/domain/repository.py`, implemented by both catalog repositories.
- Update the scoped variant and insert the committed revision in the same MongoDB transaction. Keep pending deliveries in a separate collection so variant removal and metadata saves cannot erase them. Extend `notification/infrastructure/publisher.py` to verify the revision and `notification/infrastructure/price_change.py` to deliver it immediately and retry via `background/notification_push.py`. Index pending revisions in `db/__init__.py` and activate the type in `notification/infrastructure/preferences.py`.
- Reuse authorized notification navigation, using the price notice's product action label in `notification/api/personal_router.py`. Add integration cases in `lolypos/tests/test_price_change_notifications.py`.

## Implementation walkthrough

- Direct edits and CSV updates pass the authenticated actor and store to one price-update use case. The MongoDB repository updates the scoped variant and records its revision in the same transaction. Numerically equal prices in the same currency leave the price and notice count unchanged. A CSV row that creates a variant sets its initial price.
- The trusted publisher verifies the store and variant against the recorded revision, then applies the existing independent Inbox and Push decisions. The background loop retries incomplete deliveries using the same revision. A deleted variant leaves the full notice available without a product link.
- [ASSUMPTION] The notice uses the variant name, falls back to the product name when the variant has no name, and uses the SKU if the selected label becomes empty after removing markup and URL delimiters.

## Verification

- QA passed. All 27 targeted pytest cases passed against a disposable MongoDB replica set with zero skips. Ruff passed on all 15 changed Python files after the catalog import cleanup. The local report at `.factory/runs/NOTIF-15-qa.md` records the commands and results.
- Manual acceptance remains open. The development handoff in `.factory/runs/NOTIF-15-dev.md` records the existing aggregate write concurrency limitation.

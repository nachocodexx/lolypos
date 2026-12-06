# NOTIF-16 plan — store general announcements

Status: BUILT. Manual acceptance is required. Ticket [NOTIF-16](tickets.toml). Sources [notification initiative](../initiative-notifications-platform.md), [architecture spine](../arch-spine.md), and [domain rules](../../domain-rules.md).

## Scope

- Publish one Info `system.announcement` per campaign in a single active store. The registered Spanish template uses the server-resolved store name and validated announcement text.
- Deliver to eligible active owners, managers, and workers in that store, with independent Inbox, seen, read, and Push state per recipient. Tapping the notice opens its full recipient-authorized detail.
- [ASSUMPTION] Use the trusted system producer option for this story. For example, a trusted publisher sends an approved holiday-hours notice to eligible staff in Store A. The existing fixture command can send marked notices to named test recipients today. Keep it separate from real campaign publication. A staff-facing compose action and its role permissions are outside this slice.

## Dependencies and review

- `after = NOTIF-10` is satisfied. The core notifications epic, the catalog review in NOTIF-05, and the per-type Push work in NOTIF-20 are also DONE.
- Apply STORE-02 and STORE-03 to store eligibility. Apply NOTIF-01 through NOTIF-04 to controlled content, verified sender, retry deduplication, and recipient-authorized detail. Apply NOTIF-06 and NOTIF-10 in the domain rules to device opt-in and per-type Inbox and Push preferences.
- The catalog already registers this type, and NOTIF-07 already supports marked test announcements. This story adds a real store campaign source and has no unresolved domain-rule decision within the trusted-system option.

## Done when

- A trusted source produces one notice for a stable campaign ID in one active store. The sender is verified, the title uses the stored store name, and the full approved text is available in notice detail. Apply the trusted publisher's validation and verify rejection of spoofed senders, arbitrary URLs, and inline HTML.
- An eligible owner, manager, and worker each receive an independent delivery. Inactive members and users assigned only to another store receive none. A retry preserves the notice and each recipient's seen, read, and push state.
- An Inbox opt-out prevents future inbox and push delivery. Info Push defaults off and can be enabled per type when Inbox is on and the device is opted in for the store.
- Focused integration tests cover the campaign, retries, two-store isolation, preferences, and recipient-authorized detail. For manual acceptance, publish one campaign on a disposable store and confirm each eligible recipient can open one copy of the full announcement.

## Implementation plan

- Add `lolypos/src/lolypos/contexts/notification/infrastructure/announcement.py` as a trusted producer and operator command. It takes an exact store UUID, a stable campaign ID, and approved text. The command requires `--execute` and uses the environment's application database.
- Update `lolypos/src/lolypos/contexts/notification/infrastructure/publisher.py` to require the verified announcement producer and derive the store name and eligible audience for business campaigns. Keep the demo producer's explicit recipient and fixture marker flow.
- [ASSUMPTION] Campaign IDs are scoped to a store. Keep the first campaign's text, title, and initial eligible audience. Reuse of a campaign ID with different text in that store is rejected. Retrying can finish pending deliveries for the original recipients who are still eligible.
- Update `lolypos/src/lolypos/contexts/notification/infrastructure/preferences.py` to indicate the announcement type is active in existing notification settings.
- Add integration tests in `lolypos/tests/test_store_announcements.py` for the operator entry point, campaign text/scope/sender validation, owner/manager/worker deliveries, two-store authorization, Inbox/Push gating, and independent attention state on retry. Recheck the shared publisher, preference and fixture tests during separate QA.

## Verification

- QA passed. All 36 targeted pytest cases passed against a disposable MongoDB replica set with zero skips. The tester's Ruff check passed on all four changed Python files. The local report at `.factory/runs/NOTIF-16-qa.md` records the commands and results.
- Manual acceptance remains open. Verify one campaign in a disposable store from the operator command through each eligible recipient's inbox.

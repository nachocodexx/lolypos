# NOTIF-17 — App update notices

Status: BUILT. Manual acceptance remains required.

## What it builds

- Publish one `info` `system.release_update` notification for an approved release version and an explicitly chosen recipient scope.
- Support explicitly selected recipient IDs in either a store scope or a personal/storeless scope. A store-scoped publication names the store UUID and verifies that each selected owner, manager, or worker is an eligible active member. Storeless publication must use a trusted system producer and a verified sender.
- Apply profile-wide Inbox and Push preferences, device opt-in, and stable release deduplication. Info Push defaults OFF but can be enabled by the user.
- Taps open authorized full notice detail by default, or release notes only through an approved typed destination. No producer-supplied arbitrary URL.

## Dependencies and release scope

The ticket's sequencing dependency is `NOTIF-10`, which is DONE. Supporting contracts are also DONE: `NOTIF-18` provides authenticated personal/storeless delivery and recipient-bound detail; `NOTIF-19` combines personal and selected-store inbox rows; `NOTIF-20` provides per-type Push preferences; and the inherited core notifications epic is DONE. These supporting contracts clarify readiness without expanding the ticket's `after` field.

The story covers the release-notice producer and its recipient selection, persistence, dedupe, preference handling, and tap behavior. It does not authorize a broad rollout, automatic notices on page load, arbitrary broadcasts, or a claim that every user must receive every release. Each publication names its scope and recipients according to the selected scope.

## Contract details

- **Type and audience:** Use the controlled `system.release_update` catalog entry with Info importance and the eligible owner, manager, and worker audience. Catalog validation owns Spanish copy, icon, template parameters, and destination policy.
- **Store scope:** Validate every explicitly selected recipient against the selected store's active membership and current eligible role. Preserve the existing global-role authority and current authorization checks.
- **Personal scope and privacy:** Personal/storeless delivery must enumerate recipient IDs explicitly and remain bound to each authenticated recipient in list, count, attention, and detail APIs. It is never a broadcast inferred from an empty store ID or a client version.
- **Sender:** Publication is from a verified trusted system release source, not a browser or arbitrary user-supplied sender. The rendered sender label follows the verified sender contract.
- **Version and retries:** Deduplicate by release version plus explicit scope/source identity. A retry reuses the same notice and recipient decisions, does not reset seen/read/push state, and does not silently add recipients. Apply Inbox/Push preferences and opted-in device eligibility as defined by NOTIF-09/10/20 and domain rules NOTIF-03, NOTIF-06, and NOTIF-10.
- **Destination:** Default to full in-app notice detail. A release-notes action is permitted only through a controlled typed destination that the UI authorizes; missing or inaccessible targets fall back to detail.

**[ASSUMPTION] Release source ownership and approval mechanism:** the source must be an approved trusted server-side release process, but the specific deployment/release system and the human or automated approval step are not named in the story or existing contracts. Implementation must choose and document that integration without treating client-reported versions as authoritative. If no such source exists, keep publication callable only through a narrowly authorized trusted system path; do not invent an all-user rollout.

## Files and verification expected during build

- `lolypos/src/lolypos/contexts/notification/infrastructure/release_update.py` adds an internal operator command requiring an approved version token, one explicit scope (`--store-id` or `--personal`), one or more `--user-id` values, and `--execute`.
- `lolypos/src/lolypos/contexts/notification/infrastructure/publisher.py` verifies the trusted release source, binds it to the version in the Spanish template, validates audience eligibility, and freezes the initial explicit recipient list. Marked notification fixtures retain their separate source.
- `lolypos/src/lolypos/contexts/notification/infrastructure/preferences.py` marks app update notices active in the profile's notification settings.
- `lolypos/tests/test_release_updates.py` covers operator input, publisher policy, retries, preferences, and authenticated detail and feed access. `lolypos-ui/src/features/notifications/__tests__/navigation.test.ts` proves taps in both scopes open full detail.

[ASSUMPTION] A release operator with access to the configured application environment confirms the approved version and recipient UUIDs before invoking the command. The image-publishing workflow has no notice approval step or recipient list. The command uses the exact, case-sensitive version token. Each store UUID has its own notice, and personal delivery has one notice per version. The first publication fixes the explicit audience for that version and scope, regardless of argument order. A retry with a changed audience is rejected.

The existing `detail` catalog destination satisfies the tap contract for this story. The operator supplies only a version token, scope, and recipients. No release-notes destination is configured.

Targeted verification must cover: one version published once; same-version retry preserves recipients and recipient state; distinct explicit recipients/scopes; store membership and role eligibility; storeless sender trust and recipient binding; Inbox OFF suppression; Info Push default OFF and enabled opted-in delivery; no push without device opt-in; authenticated personal feed/detail privacy across users and stores; no arbitrary URL; and detail fallback for missing/inaccessible release notes. Manual acceptance must confirm a release notice appears only for its explicitly selected recipients, a personal/storeless notice is visible only to each named signed-in recipient, the store scope reaches only eligible members, retry does not create another item, preferences control delivery, and tapping opens detail or authorized release notes.

## Source acceptance criteria

Keep the ticket's `done_when` verbatim in the board: an approved system release source publishes one Info `system.release_update` notice per version and explicit recipient scope, including personal/storeless recipients, to eligible owners, managers, and workers; preferences and dedupe work; Info Push can be enabled on an opted-in device; taps open full detail or authorized release notes; client version strings and page loads do not trigger publication.

## Verification results

- Scoped QA passed. The targeted pytest run passed all 47 cases against disposable MongoDB with zero skips. Ruff passed on all four changed Python files after the unused test import was removed. See `.factory/runs/NOTIF-17-qa.md` for recorded commands and results.
- UI checks were outside this QA scope. Manual inbox and device acceptance remain open.

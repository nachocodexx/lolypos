# Notifications platform initiative

Status: APPROVED as a migration of two existing proposals. Sources: [notification domain and bell](../notifications-domain.md) and [inventory reorder alerts](../inventory-reorder-notifications.md). Both originals remain intact as technical reference archives.

## Requirements

- **R1** (notification domain proposal): Persist user-facing notifications separately from per-recipient seen/read delivery state, with scoped authorization and typed destinations.
- **R2** (notification domain proposal): Provide an in-app bell and inbox with unseen counts, independent read actions, pagination, store switching, and safe unknown-type fallback.
- **R3** (notification and inventory proposals; INV-05 decision, 2026-11-30): Produce durable, deduplicated inventory reorder episodes from stock and threshold transitions, including reconciliation. Enabled product/variant reorder alerts require `reorder_point >= 1` in UI and backend; `0` or `null` disables both low-stock and out-of-stock notices.
- **R4** (both proposals): Offer optional device push only after the in-app record exists; subscription and delivery must respect store access.
- **R5** (both proposals): Verify retries, two stores and recipients, authorization, cutoff semantics, destination failures, and mobile/device behavior.
- **R6** (user decisions, 2026-11-29–30; catalog and trusted publisher DONE, business producers DRAFT): Define a controlled catalog with stable `test`, Spanish templates and icons for announcements, stock, alerts, security, changes, and updates. Owners and managers are eligible for business types, including each committed worker sale, sale return/cancellation, and shift open/close; critical store-access security changes are owner-only. Workers are eligible for test, general announcements, low/zero stock, price changes, app updates, and their own shift-ending reminder. No digest for worker sales; owner self-sales are excluded. Notify owners/managers of every valid nonzero cash difference. Store Spanish text now and defer English rendering to a later editorial pass. See [architecture spine](arch-spine.md).
- **R7** (user decisions, 2026-11-30 and 2026-12-01; APPROVED script, queued after NOTIF-20): Provide a local preview-first `send_notification.sh` with an exact active local store name or ID, or explicit personal scope, one or more usernames, type, validated template parameters, and optional explicit push. Require `--execute` to write. For `system.announcement`, accept `--param message=...`, map it to `approved_message`, and derive `store_name` from the selected store. Bound `--count` to 1–20 and `--interval-seconds` to 0–60. Defer marked test-notice cleanup to NOTIF-23. See [architecture spine](arch-spine.md).
- **R8** (user decisions, 2026-11-29–30 and 2026-12-01; NOTIF-09 DONE, push extension in NOTIF-20): Inbox defaults ON for every eligible type and applies profile-wide to future delivery without removing history; Critical inbox stays mandatory/on. Every type has a separate Push setting: Warning and Critical default ON, Info defaults OFF, and users may toggle Push for any type, including Info, while Inbox is ON. Turning Inbox OFF for a noncritical type stops all delivery and disables its Push control. Device push opt-in and foreground sound remain separate.
- **R9** (user decision, 2026-11-30; DRAFT implementation): The owner sets store shift-reminder N from 1–60 minutes, default 5; a checker runs every 15 seconds and sends one warning for each worker's open scheduled shift only before its scheduled end and actual closure. Owners/managers remain eligible for that business type.
- **R10** (user decision, 2026-11-30; DRAFT implementation): A notification may have no store, but always has a verified sender and one or more explicit recipient IDs. Only trusted system producers may publish storeless notices. Personal notices appear in a user-authorized feed and count independently of active-store access.
- **R11** (user decision, 2026-11-30; BUILT pending device review): A low-stock episode reaching zero produces a second, critical inbox delivery and one zero-stage push attempt for each opted-in device. No further zero push occurs until stock rises above the reorder point and a later episode opens.

## Constraints

- **C1** (notification domain proposal): Xolo remains identity provider; LolyPos owns recipient selection and store authorization. Never trust a browser-supplied user ID.
- **C2** (notification domain proposal): `seen_at` and `read_at` are independent, per-recipient, monotonic; read implies seen. Bulk actions use a server cutoff.
- **C3** (inventory proposal, clarified by R11 and INV-05): One active alert episode per `(store_id, inventory_scope, scope_id)` when alerts are enabled; retries must not duplicate a low-stage or zero-stage notification or push attempt. The required first zero-stage escalation is a distinct delivery within the same episode; only restocking above a positive reorder point resets eligibility for another zero-stage push. A disabled `0`/`null` threshold cannot emit either stage.
- **C4** (both proposals; 2026-12-01 push policy): Push is optional, requires Inbox ON, the per-type Push setting ON, and an opted-in device, and keeps sensitive detail out of payloads. Turning Inbox OFF for a noncritical type stops both inbox and push delivery and disables that type's Push toggle in Settings.
- **C5** (notification domain proposal; DRAFT extension): Type, importance, template parameters, icon, and destination use a controlled registry with safe fallback for older clients and deleted targets.
- **C6** (local fixture proposal; DRAFT extension, user decision 2026-11-30): Test writes stay local, bounded, explicitly store- or personal-scoped, recipient-scoped, deterministic, preview-first, and distinguishable from real business notifications. An exact active local store name is accepted alongside store ID without a demo prefix; count and interval are limited to 1–20 and 0–60 seconds.
- **C7** (recipient and preference rules, 2026-11-29 and 2026-12-01): Resolve active store membership and the recipient's profile-wide per-type Inbox and Push preferences before delivery. A verified system or authenticated user actor is separate from the recipients. Preference changes affect future events only and cannot erase prior history; Critical Inbox cannot be disabled. The new per-type Push setting belongs to NOTIF-20, not the completed NOTIF-09 build.
- **C8** (shift reminder, 2026-11-29–30): Use scheduled end in store time, a 1–60-minute owner setting (default 5), a 15-second server check, and an idempotent per-shift/recipient key. Publish only before both scheduled end and actual closure.
- **C9** (personal notification boundary, 2026-11-30): Personal delivery and counts are scoped by authenticated recipient, never by a browser-supplied user ID. A storeless publisher must prove trusted system authority and explicitly select recipients; user-origin storeless publication is disallowed. The active-store inbox may include personal notices once without exposing another store's records.
- **C10** (zero-stock escalation, 2026-11-30): Keep one active episode per inventory scope; use a separate stable zero-stage notification/recipient key. A retry must not create another inbox item or queue another push. Device delivery still depends on browser opt-in and push transport.

## Boundaries

The inventory producer now emits `inventory.reorder_point_reached` and a separate `inventory.out_of_stock` stage. Current delivery covers active owners/managers for stock; worker delivery, other new producers, per-type settings, personal/storeless feed, and the owner-set reminder are requested but not built. The zero-stage second delivery and push are BUILT pending device review. English rendering is deferred to a later editorial pass; any organization-wide broadcast policy remains open. Existing source proposals contain illustrative API names and historical observations; current implementation routes take precedence when documenting deployed behavior.

R6–R11 are planning scope. Storeless personal delivery does not authorize a broadcast to all users, user-origin storeless sends, sign-in security signals sourced from Xolo, or arbitrary message creation through a public API. Only committed store-access changes are security events in v1; revoked users get no store-scoped security notice. `security.store_access_changed` is critical, owner-only, and cannot be disabled by a type preference. All notification rows must open an authorized destination or an in-app detail view; current UI only follows product/variant routes. A narrow early fixture may reuse `system.announcement`, but the full test script must use the trusted catalog/publisher to respect preferences. The stable test type is `test`, not `demo.test`.

## Done when

Core then inventory epic stories have implementation evidence, backend integration and live device checks pass, and the user marks each story DONE. The inventory epic depends on the core epic for acceptance, even though both have code present now.

R6–R11 implementation must preserve C1–C10 and pass the architecture spine's audience, sender, store/personal scope, action, preference, timing, zero-escalation, and local-fixture checks before the user marks associated stories DONE. NOTIF-06 arrival cues and the core epic are DONE by user sign-off; inventory and expansion work remain open.

## Planning gate

The [architect-owned spine](arch-spine.md) records current contracts, two external reference comparisons, confirmed owner/manager/worker audiences, and the new personal-feed and zero-stage contracts. Existing core/inventory behavior remains the accepted baseline; personal scope, publisher/catalog, preferences, timed reminder, producer hooks, and test wrapper remain separate stories. The zero-stage escalation is BUILT pending device review.

## Epics and stories

Statuses and HITL flags follow the master backlog and the matching epic boards.

### Core notifications

| ID | Title | Plain-English summary | Status | Manual check (HITL) |
| --- | --- | --- | --- | --- |
| NOTIF-01 | Persist recipient-scoped notification model | Stores each recipient's notification and independent seen or read state without duplicates. | DONE | No |
| NOTIF-02 | Bell and inbox flow | Adds a bell and inbox with counts, pagination, store switching, and safe links. | DONE | Yes |
| NOTIF-03 | Optional browser push | Offers browser push alerts when a device opts in and supports removing subscriptions. | DONE | Yes |
| NOTIF-04 | Core backend integration verification | Verifies notification access, store separation, arrival cutoffs, and deleted-link handling in integration tests. | DONE | No |
| NOTIF-06 | Foreground notification arrival cues | Adds an accessible red bell badge and a brief, optional animation and soft sound for new arrivals. | DONE | Yes |

### Inventory reorder alerts

| ID | Title | Plain-English summary | Status | Manual check (HITL) |
| --- | --- | --- | --- | --- |
| INV-01 | Durable alert episodes and reconciliation | Keeps one durable inventory alert episode per stock scope through stock changes and reconciliation. | DONE | No |
| INV-02 | In-app inventory alert delivery | Delivers stock alerts to the owner and manager inbox with authorized inventory links. | BUILT | Yes |
| INV-03 | Inventory alert integration verification | Enforces positive enabled reorder points, disables alerts at zero or null, and checks sales, restocks, retries, shared stock, and separate stores. | DONE | No |
| INV-04 | Push and device verification | Prevents retrying a device that already accepted an alert; installed-PWA Android/iOS push checks still need human review. | BUILT | Yes |
| INV-05 | Threshold and recipient policy decision | Sets zero or null reorder points to disable alerts, requires a positive point when enabled, and confirms worker and zero-stock policies. | DONE | Yes |
| INV-06 | Distinct zero-stock escalation and second push | Creates one separate critical zero-stock notice and distinct push marker per episode; installed-device checks remain. | BUILT | Yes |

### Notification catalog, preferences, and test sender

| ID | Title | Plain-English summary | Status | Manual check (HITL) |
| --- | --- | --- | --- | --- |
| NOTIF-05 | Decide notification catalog, audiences, and defaults | Settles Spanish copy, roles including manager sale reversals, action links, and delivery defaults; implementation remains in later stories. | DONE | Yes |
| NOTIF-08 | Trusted typed publisher and recipient registry | Adds a trusted publisher that validates notification types, senders, recipients, and delivery rules. | DONE | No |
| NOTIF-18 | Personal notification feed and scoped attention API | Adds recipient-only personal list, counts, seen/read, and detail routes alongside one authorized selected store. | DONE | No |
| NOTIF-10 | Actionable notification detail and route fallback | Opens store inbox rows and direct personal notice links in an authorized destination or safe detail view; NOTIF-19 adds personal inbox rows. | DONE | Yes |
| NOTIF-19 | Combined personal and active-store bell/inbox | Shows personal and active-store notices together in the bell and inbox, with rows opening NOTIF-10 detail and actions, without mixing other stores. | DONE | Yes |
| NOTIF-09 | Per-type notification settings | Shows types for the user's global role, labels future types Not active yet, and lets people turn noncritical types on or off; manual Settings checks await NOTIF-07. | DONE | Yes |
| NOTIF-20 | Personal and worker push eligibility | Adds personal and worker push plus a per-type Push switch for every severity. Inbox OFF stops all delivery and disables the Push switch. Physical device verification remains pending. | DONE | Yes |
| NOTIF-07 | Type-aware send_notification.sh test command | Previews typed test notices for named recipients by default. `--execute` publishes marked fixtures and respects push preferences. Manual verification remains pending. | DONE | Yes |
| NOTIF-23 | Marked test-notice cleanup | [Deferred work](../backlog/deferred-work.md#notifications) tracks preview and cleanup of one marked local test run. | DEFERRED | Yes |
| NOTIF-24 | Restore deployed Web Push and verify device delivery | Validates VAPID configuration and serves worker scripts without caching. The user verified live HTTPS delivery on a device via Cloudflare Tunnel. | DONE | Yes |
| NOTIF-11 | Owner notice for a worker sale | Notifies eligible owners and managers of each committed worker sale and opens authorized notice detail. The user verified checkout and detail on device. | DONE | Yes |
| NOTIF-12 | Owner notices for worker shift open and close | Notifies eligible owners and managers when a worker shift opens or closes, including automatic closure. | BUILT | Yes |
| NOTIF-22 | Cash difference notice on shift close | Warns owners and managers when a closed shift has any cash difference. | DRAFT | Yes |
| NOTIF-13 | Worker shift-ending reminder | Warns the worker and eligible owners and managers before a scheduled shift ends using the owner's chosen lead time. | DRAFT | Yes |
| NOTIF-14 | Worker stock alert delivery | Delivers eligible low-stock and zero-stock alerts to workers without duplicate episodes. | DRAFT | Yes |
| NOTIF-15 | Price-change notices for all workers | Tells store staff when a variant price changes, with a product link. | BUILT | Yes |
| NOTIF-16 | Store general announcements | Sends approved store announcements to eligible staff inboxes. | BUILT | Yes |
| NOTIF-17 | App update notices | Sends one approved app update notice per release to explicitly selected recipients. | BUILT | Yes |
| NOTIF-21 | Owner security notices for staff access changes | Sends a critical, owner-only notice after committed staff access changes, respecting store scope and revocation. | APPROVED | Yes |

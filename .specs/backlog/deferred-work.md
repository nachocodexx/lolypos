# Deferred work and open decisions

This file records source-proposal ideas that are not approved build stories in the current migration. The original proposals remain linked from `.specs/README.md` for full technical detail.

## Mobile UX

- [ASSUMPTION] A bottom navigation may improve scan/search/cart access, but the working app-bar approach should be reviewed before replacing it. Source: UX-07 and the visual-direction section of `mobile-ux-backlog.md`.
- UX-07 was marked DONE by explicit user request on 2026-11-26, but the owner-only **Catálogo** drawer link to `/owner/catalog` described in its `done_when` was not built. The owner dashboard still links to the catalog hub. If direct drawer access remains desired, approve a separate story; do not count UX-07 closure as evidence that the link exists.
- Shared color-token rework and spreading new form patterns across screens need a separately approved design. Preserve current purple identity in the meantime.
- UX-14 is a review story only. Dashboard implementation needs a selected layout and a separate story.
- The four-button payment-selector proposal is closed by user confirmation; it is not deferred implementation work.
- UX-17 was marked DONE by user test on 2026-11-26. The sales and worker-sales tour descriptions in `src/pages/shoppingcart.vue` still say **CONFIRMAR PEDIDO**, while the live button says **CONTINUAR AL COBRO**. Align tour wording in a separate small story when tour copy is next edited.

## Notifications

- NOTIF-19 was marked DONE by explicit user sequencing direction on 2026-12-01. Its phone-width, keyboard, screen-reader, browser Back, and live personal-arrival checks were not reported as completed; review them after NOTIF-07 `send_notification.sh` is built. The build evidence remains in `story-notif-19-plan.md`.
- NOTIF-09 was marked DONE by explicit user sequencing direction on 2026-12-01. Its Settings phone-width, keyboard, and screen-reader checks were not reported as completed; review them after NOTIF-07 `send_notification.sh` is built. The build evidence remains in `story-notif-09-plan.md`.
- The user marked NOTIF-07 and NOTIF-20 DONE. The test command is available for manual inbox, detail, delayed arrival, and physical desktop, Android, and iOS push checks. Results for those checks have not been reported.
- The user revised push policy on 2026-12-01: any severity, including Info, may push when Inbox and that type's separate Push switch are ON and an eligible device is opted in. Inbox OFF for a noncritical type stops both inbox and push delivery and disables its Push toggle in Settings. NOTIF-09 is DONE with an Inbox-only `enabled` flag; NOTIF-20 owns the per-type Push settings and delivery migration. Do not treat Info push as available in current code before NOTIF-20 is built.
- **NOTIF-23 — Marked test-notice cleanup.** Deferred by the user because it is not needed now. If reopened, preview one explicitly scoped local fixture run by trusted marker and run ID, then require explicit execution to remove its notices, linked recipient records, and `notification_delivery_decisions`, including decisions for recipients who opted out. Protect business data and other runs and scopes. Command syntax and automatic retention remain open. [Preserved acceptance criteria](../initiative-notifications-platform/epic-notification-expansion/tickets.toml)
- INV-05 settled the threshold rule: `reorder_point = 0` or `null` disables low/zero stock alerts; enabled product/variant alerts require a positive threshold. INV-03 tracks UI/backend implementation and verification of the change from the current value-object behavior.
- Worker low/zero stock eligibility is confirmed and tracked in NOTIF-14; a separate zero-stage notice and one second push attempt per episode are confirmed and tracked in INV-06. Global/store-wide announcement behavior remains in the notification expansion epic.
- Broader notification types, message localization/template parameters, user delivery preferences, and live transport require separate contracts and stories.
- Any further push escalation/rate policy beyond the confirmed low and zero stages needs an explicit decision.

## Confirmed backend hardening (2026-12-01)

These are approved business rules from [domain-rules.md](../domain-rules.md). They are now tracked as DRAFT stories in [epic-domain-hardening](../initiative-domain-hardening/epic-domain-hardening/tickets.toml): HARD-01, HARD-02, and HARD-06 map to HARDEN-01; HARD-03 maps to HARDEN-02; HARD-04 maps to HARDEN-03; HARD-05 maps to HARDEN-04. They are not implemented by the NOTIF-09 board approval or the NOTIF-10 sequencing sign-off. Add focused authorization and cross-store tests when each item is built.

- **HARD-01 — Enforce one authoritative global role (AUTH-03):** Use `UserProfile.role` for every store and route permission decision. Prevent per-store role overrides; require `StoreUser.role` to match the profile's exact `OWNER`, `MANAGER`, or `WORKER` value in all stores, including existing assignments. Code: `lolypos/src/lolypos/contexts/store/domain/store.py`, `lolypos/src/lolypos/contexts/store/application/use_cases.py`, `lolypos/src/lolypos/shared/infrastructure/authorization/default_service.py`, `lolypos/src/lolypos/api/guards.py`.
- **HARD-02 — Owner-only create-store (AUTH-05):** Require global `OWNER` in the create-store backend route; reject `MANAGER` and `WORKER`, regardless of client UI. Code: `lolypos/src/lolypos/contexts/store/api/router.py`.
- **HARD-03 — Inactive-store guard (STORE-03):** In `api/guards.py` and related authorization paths, reject operational writes when `StoreStatus != ACTIVE`; hide inactive stores from managers/workers and allow only owner reads. Test direct API calls and notification scope. Code: `lolypos/src/lolypos/api/guards.py`, `lolypos/src/lolypos/shared/infrastructure/authorization/default_service.py`.
- **HARD-04 — Sale actor, store, and shift binding (POS-07):** In `CreateSaleUseCase`, require `shift.store_id == store_id` and `shift.user_profile_id == caller` before any sale or inventory write. Test another worker's shift and another store. Code: `lolypos/src/lolypos/contexts/sale/application/use_cases.py`, `lolypos/src/lolypos/contexts/sale/api/router.py`.
- **HARD-05 — Authorized sale reads (POS-09):** Require active assignment in `sale.store_id` for sale detail, shift-sale list, and receipt routes, while respecting inactive-store owner read-only policy. Test other users, stores, and revoked access. Code: `lolypos/src/lolypos/contexts/sale/api/router.py`, `lolypos/src/lolypos/api/guards.py`.
- **HARD-06 — Owner-only staff creation and global-role changes (AUTH-06):** Allow only a global `OWNER` to provision new staff accounts or set/change a user's global role. Keep manager `store:manage_users` only for assigning an existing user and activating/deactivating store access; block manager role changes. Code: `lolypos/src/lolypos/contexts/identity/api/router.py`, `lolypos/src/lolypos/contexts/store/api/router.py`, `lolypos/src/lolypos/contexts/store/application/use_cases.py`.

## Bilingual documentation

- DOC-02 through DOC-07 are paused for now at the user's direction. Their editorial, diagram, scope, publication, navigation, and CI work remains deferred; resume only when the user reopens bilingual documentation.
- Decide whether API request/response schemas and Mongo documents belong in the bilingual reference or a separate larger pass.
- Select default public language (`es` was proposed) and whether to use one or two Zensical builds; retain working links and `lang` metadata.
- Decide when, if ever, older English architecture pages are translated. The current domain-reference initiative does not include all prose documentation.

## Planning gate

Architect-owned `arch-spine.md` files and external-system comparisons are pending for redesigns or new shared contracts. Existing `BUILT` work can be reviewed against current behavior; do not treat these deferred ideas as approved source edits.

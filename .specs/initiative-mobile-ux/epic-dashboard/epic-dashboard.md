# Dashboard phone review

Status: DONE by explicit user test and sign-off on 2026-11-29. The dashboard epic is closed. See the [build plan and walkthrough](story-ux-14-plan.md), [dashboard architecture](arch-spine.md), and [phone UX design](ux-14-dashboard-design.md). Source: [UX-14](../../mobile-ux-backlog.md) and the user's compact-dashboard customization request.

## Requirements
- **R1** (initiative R5, UX-14): Review the current compact management grid as the default dashboard, with Operación actual, Resumen financiero, Ritmo de ventas, and Más vendidos below it in that order.
- **R2** (user's 2026-11-28 request and follow-up): Review a three-dot header menu with the text action **Personalizar panel**, replacing the compact-mode toggle. Its full-screen dialog chooses section visibility and order through grip-handle dragging plus an accessible **Mover** alternative.
- **R3** (user's request): Preserve the six-destination management grid and a clear path to scanning; keep information readable and easy to reach on phones.
## Constraints
- **C1** (initiative C2): Device review at 320, 360, and 390 px and Android/iOS drag checks remain HITL before user DONE sign-off.
- **C2** (existing profile boundary and user approval): The dashboard-specific local compact flag is separate from profile appearance.compact_mode. Saved section choices belong to the owner profile across devices.
## Boundaries
- UX-14 approves only the owner dashboard layout, its full-screen customization, and profile layout preference described in the [architecture](arch-spine.md).
- Dashboard metric definitions, management routes, and the separate profile compact-mode preference remain outside this review.
## Done when
- The compact management grid, active-store context, and scan action stay visible. The default information order, overflow menu, drag-and-move dialog, and truthful metric labels match the [UX design](ux-14-dashboard-design.md).
- Automated checks pass, phone/browser findings are recorded, and the user explicitly marks UX-14 DONE. `hitl = true` until then.

## Build review

- The compact management grid, active-store context, and scan footer now remain visible. The four information sections follow the profile's saved order and visibility. The former local compact toggle and carousel are removed from this page.
- The menu/editor follows the [UX design](ux-14-dashboard-design.md). Dragging has a grip and the **Mover** menu provides keyboard and single-tap alternatives. The profile patch uses the existing settings route and changes only `exploration.dashboard_layout`; a failed save leaves the active layout intact.
- Automated evidence and remaining device checks are in the [UX-14 build plan](story-ux-14-plan.md). No Android/iOS or cross-device review is claimed yet.

## Retrospective (2026-11-29)

- UX-14 was the epic's only story. The user reported testing it and explicitly marked it DONE. Separate evidence for 320/360/390 px, Android/iOS drag, keyboard, browser Back, and cross-device persistence was not supplied with that sign-off.
- The build follows the [architecture](arch-spine.md): the compact management grid and scan route remain available, the information sections are ordered from the owner's profile, and the full-screen editor uses the existing profile settings PATCH. The obsolete dashboard-only local compact toggle was removed while the unrelated `appearance.compact_mode` preference stayed intact.
- The [UX design](ux-14-dashboard-design.md) refined labels to reflect current shift income, store-lifetime sales revenue, rolling time windows, and variant rankings. The dashboard hides unlabeled mock analytics figures when a response is malformed. These refinements stay within the approved presentation boundary; no material architectural drift was found.

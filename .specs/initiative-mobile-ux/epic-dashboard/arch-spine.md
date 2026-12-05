# UX-14 dashboard architecture proposal

Status: APPROVED by the user on 2026-11-29 for UX-14 implementation. See the [phone UX design](ux-14-dashboard-design.md) and [epic spec](epic-dashboard.md).

## Current path

- `lolypos-ui/src/pages/owner/dashboard.vue` has two mutually exclusive views. The current default is the large header, **Operación actual** cards, a one-card-at-a-time management carousel, **Resumen financiero**, **Ritmo de ventas**, and **Más vendidos**. Compact view has a small header, active-store card, and the existing six-destination two-column management grid; all four information sections are hidden in that view.
- `lolypos-ui/src/stores/settings.ts` initializes `compactDashboard` from the device-local `lolypos_compact_dashboard` key, defaulting to `false`. This is separate from profile `appearance.compact_mode`; the latter must not be repurposed for the owner dashboard.
- The dashboard currently calls `analyticsStore.fetchAll()` on entry, even in compact view. Summary, periodic, and product analytics each have their own loading/unavailable state. `src/features/owner/ui.ts` supplies the six management destinations. The scan footer is disabled while any dashboard data loads.
- `/profile/me/settings` already supports partial patches to the signed-in user's settings. The owner report's top-K preference uses `exploration`; a dashboard layout preference fits the same per-user boundary without a new endpoint. The approved layout belongs to the owner across stores and devices, while metrics still use the active store.

## Requirements

- **R1** (user's 2026-11-28 request): Make the current compact header and two-column **Módulos de gestión** grid the default dashboard presentation. Keep the six destinations and their routes. Remove the normal/carousel mode switch from the dashboard.
- **R2** (user request): Place **Operación actual**, **Resumen financiero**, **Ritmo de ventas**, and **Más vendidos** below the grid in that default order, using the existing data and clear short headings.
- **R3** (user request and 2026-11-28 UX refinement): A three-dot **Opciones del panel** menu in the dashboard header contains the labeled **Personalizar panel** action. Its full-screen dialog lets the owner show or hide each information section and reorder all four by a drag handle or a **Mover** menu with **Subir/Bajar** actions. The saved order must survive closing the app and signing in on another device. The management grid, active-store context, and scan action stay visible and fixed; the four information sections are configurable.
- **R4** (existing dashboard behavior): Reordering or hiding a section changes presentation only. Active-store data, report calculations, routes, and independent loading/error states stay intact. Hidden sections do not block use of management modules or the scan action.

## Constraints

- **C1** (initiative C1/C2): Reuse the current Vue, Vuetify, Tailwind, and Pinia patterns; preserve the purple identity and verify 320, 360, and 390 px layouts with keyboard and touch.
- **C2** (identity contract): Store one owner-specific `exploration.dashboard_layout` preference via the existing profile settings read and PATCH. Define stable section IDs `operation`, `finance`, `sales_pace`, and `top_products`; validate no duplicate or unknown IDs and append any newly supported section to older saved layouts. Missing preference means the default order with all four visible. The user approved profile-backed persistence on 2026-11-29.
- **C3** (saving and failure): The dialog edits a draft. Cancel or Back discards it; Save persists a partial `exploration` patch, then updates the dashboard. A failed save keeps the draft open with retry feedback and leaves the previous layout active. Do not send a stale full-profile copy that could overwrite unrelated settings.
- **C4** (accessibility): Use semantic navigation controls for management cards, an accessible overflow-menu button, and labeled switches and move actions in the dialog. Focus enters the dialog and returns to the three-dot trigger. Dragging is optional; a one-tap and keyboard-operable move menu provides the same reorder function.

## Approach and trade-offs

| Approach | Latency | Fault tolerance | Complexity | Operational trade-off |
| --- | --- | --- | --- | --- |
| Keep device-local compact flag and add local section order | Immediate local render and save | Usable offline, but each browser can show a different layout and clearing storage loses it | Small UI-only change | Leaves a second owner preference system alongside profile settings |
| **Recommended: profile-backed layout with a default-first grid** | Grid renders immediately; one existing profile read/patch saves the layout; metric requests remain independent | Missing/failed profile read uses safe default; failed save leaves prior layout | Additive profile field plus one dialog and section renderer | Same layout on the owner's devices; no new endpoint or metrics storage |
| Store-specific dashboard layout | Requires active-store context and a store-level read/write path | Layout may unexpectedly change on store switch | More authorization and state synchronization | Extra configuration per store and a wider settings contract |

Established systems offer useful comparisons. [Shopify's Analytics dashboard](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/overview-dashboard/customizing-overview-dashboard) lets users add, remove, reorder, and reset sections; its editor is desktop-only, so using the same concept in a phone dialog is an inference for LolyPos. [Square Dashboard](https://squareup.com/help/us/en/article/5618-get-started-with-the-square-dashboard-app) makes a few mobile destinations immediately accessible and saves their customization. [Google Analytics Home](https://support.google.com/analytics/answer/11197963?hl=en-19) preserves each user's metric choices across sessions. These references support stable navigation, editable information, and per-user persistence; they do not imply a new LolyPos analytics service.

| External reference | Latency | Fault tolerance | Complexity | Operational trade-off for LolyPos |
| --- | --- | --- | --- | --- |
| Shopify section editor | Saves a layout change; cards then render in the new order | Reset restores a usable default | Rich card resizing and sections are more than this dashboard needs | Borrow show/hide, order, and reset; omit free-form card layout |
| Square Dashboard mobile customization | Frequently used destinations stay close at hand | Navigation remains available if metrics fail | Simple finite set of destinations | Keep the current management grid fixed, with metrics below |
| Google Analytics per-user Home choices | Saved choices are restored on later visits | Defaults cover first use or unavailable preferences | Requires preference persistence | Reuse the existing owner profile instead of a store-wide setting |

## Implementation contract

1. Treat the compact grid as the only dashboard mode. Use a small header, active-store context, six existing management routes, then render the four information sections from a stable ordered registry. The default order is `operation`, `finance`, `sales_pace`, `top_products`.
2. Add `dashboard_layout` to profile exploration domain, Mongo document/default, API and auth DTOs, and UI profile type/store. Validate its ordered section entries and `visible` booleans at the API boundary. Read old profiles with the default. Use the existing partial settings PATCH and apply the returned value only after success. Keep `appearance.compact_mode` and other settings unchanged.
3. Replace the two compact-toggle icons with a three-dot **Opciones del panel** menu in the dashboard header; its text item **Personalizar panel** opens the full-screen Vuetify dialog. The dialog edits a copy, offers visibility switches, grip-handle drag reorder, a per-row **Mover** menu with **Subir/Bajar** alternatives, **Restablecer**, **Cancelar**, and **Guardar cambios**. Closing without saving leaves the dashboard unchanged. Follow the [UX review](ux-14-dashboard-design.md) for truthful metric labels and phone card density.
4. Keep the existing analytics sources and store-scoped calculations. Initially retain the current independent reads rather than coupling dashboard order to fetch order. Hide only presentation; metric failure must not disable the grid or scan footer. A later performance ticket can fetch only visible sections after measuring the effect.
5. Verify default, old-profile fallback, save/reload on another device, invalid/duplicate IDs, all sections hidden, save failure, store switch, keyboard and screen-reader order, 320/360/390 px, and Android/iOS scrolling. Record human checks before the user marks the eventual build DONE.

## Boundaries

- No change to metric definitions, ranking, time windows, report endpoints, management routes, global navigation, or the separate `appearance.compact_mode` preference. The UX proposal clarifies labels to match those existing data contracts.
- No arbitrary card resizing, custom widgets, drag-only ordering, or store-specific layout in this proposal.
- This architecture applies only to the approved UX-14 dashboard story.

## Done when

- The user approved the fixed-grid default and per-owner layout direction on 2026-11-29. UX-14 carries `hitl = true` for device review.
- The later build can be verified against R1–R4, C1–C4, the UX checklist, and the profile compatibility cases above.

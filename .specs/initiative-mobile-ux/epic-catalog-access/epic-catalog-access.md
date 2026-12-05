# Catalog access and navigation

Status: DONE by explicit user sign-off on UX-07–09 and UX-11–13. Sources: [UX-07–09 and UX-11–13](../../mobile-ux-backlog.md) and the [catalog architecture spine](../arch-spine.md).

## Requirements
- **R1** (initiative R2, UX-07–09): Common destinations and the actions relevant to each catalog page are discoverable at phone widths.
- **R2** (initiative R2, UX-11–13): Camera fallbacks, legible font settings, and semantic profile navigation remain usable.
- **R3** (architecture spine R2, UX-08): Marcas and Categorías use the same compact task-header hierarchy as Productos and Variantes.
- **R4** (architecture spine R3, UX-09): Marcas and Categorías have full-width local search and labeled create/CSV access, with both CSV operations reached through Más and the existing dialog.
## Constraints
- **C1** (initiative C1–C2): Keep approved colors; review 320/360/390 px and assistive input.
- **C2** (source UX-11): Manual UPC entry stays available if scanning fails.
- **C3** (architecture spine C1): Preserve roles, routes, local search behavior, brand/category CRUD, category tree, CSV import/export behavior, and the completed product/variant layouts.
- **C4** (architecture spine C2): Preserve catalog tour IDs and sequence; update tour wording when the add control is no longer a `+` icon.
## Boundaries
- A bottom navigation is an alternative, not an approved replacement for current navigation.
- The UX-07 change belongs in the shared drawer, not duplicated page controls. No local scanner/filter buttons are added to Marcas or Categorías.
- No four-page header component extraction is a prerequisite for UX-08/09. Keep the existing `CatalogCsvDialog` and its import/export workflow.
## Done when
- From all four owner catalog pages, the same app-bar/drawer shell reaches Catálogo, Escáner, Buscar productos, and Carrito; Catálogo is an owner-only drawer link and is reachable without a tour.
- Marcas and Categorías show compact headers, full-width accessible local search, labeled 48 px primary create actions, and a labeled Más path to both CSV operations through the existing dialog. Existing list/tree, CRUD, CSV, and catalog tours work.
- 320/360/390 px and assistive-input reviews find no regressions in completed product/variant pages. All six source observations have reviewed behavior and required HITL checks, then the user marks stories DONE.

## Verification finding and build boundary

- User review found only two catalog pages complete. UX-08/09 now cover the previously missing `brands.vue` and `categories.vue` headers and controls. The user marked them DONE; the phone, browser, and assistive-input checks were not separately recorded. The prior product and variant catalog work remains built.
- **UX-07 original build contract:** the shared app bar already exposes search and cart, and the drawer already exposes scanner. The planned owner-only **Catálogo** drawer entry to `/owner/catalog` was not built; it is now deferred after user closure. The earlier page-only UX-07 target files remain superseded.
- **UX-08 contract:** use `rounded-[20px]`, `p-4`, and `text-lg` for the Marcas/Categorías header card, hiding decorative icon and helper text on phones while keeping each page's identity and useful desktop context.
- **UX-09 contract:** give each local search its own full-width row and explicit accessible name; use a visible **Añadir marca** or **Añadir categoría** primary action. Follow the completed-page CSV path: **Más** → **Importar o exportar CSV** → existing dialog with separate **Exportar** and **Importar** operations. Keep the add-button tour IDs and revise tour copy that says `+`.
- The original build order was one story per developer session, with UX-09 following UX-08 because the controls sit inside its compact header. Preserve brand/category CRUD, the category tree, CSV workflow, tours, and product/variant layouts in any follow-up work.

## User closure and remaining evidence

- On 2026-11-26, the user explicitly marked UX-07, UX-08, and UX-09 DONE. UX-08/09 had implementation and passing type check, unit suite, and build results; their device/assistive-input verification was not separately recorded.
- UX-07 did not receive its planned owner-only **Catálogo** drawer link. The current shared app bar and drawer still expose the other navigation destinations, and the owner dashboard links to the catalog hub. Its DONE status records the user's closure instruction, not implementation of that specific link. The unresolved link is tracked in [deferred work](../../backlog/deferred-work.md).
- On 2026-11-26, the user explicitly marked UX-12 and UX-13 DONE. Separate phone review of font-size extremes and keyboard/screen-reader review of the profile link were not recorded; the story notes preserve that distinction.
- On 2026-11-26, the user explicitly marked UX-11 DONE. Camera-failure and manual-entry paths exist in code; separate permission-denial and no-rear-camera device evidence was not recorded.

## Retrospective

- All six stories are DONE by user sign-off, so this epic is closed. Product/variant catalog surfaces and the later Marcas/Categorías headers now follow the compact hierarchy in the architecture spine. Marcas/Categorías use full-width search, labeled create controls, and the shared CSV dialog through Más. No four-page header component was extracted.
- UX-11's scanner fallback is implemented in the scanner page and variant UPC editor. The build did not change stock accounting or the existing manual-entry path.
- The planned owner-only Catálogo drawer link from UX-07 was not built. User closure of UX-07 did not verify that acceptance criterion; the unresolved shortcut remains in [deferred work](../../backlog/deferred-work.md). This is the recorded architectural drift.
- The user accepted closure without separate device/browser evidence for several `hitl = true` checks, including UX-11. Preserve the review notes rather than treating sign-off as independent test proof.

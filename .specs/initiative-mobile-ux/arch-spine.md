# Mobile catalog access architecture spine

Status: proposed implementation contract for UX-07, UX-08, and UX-09. This document records a read-only code review; it does not change story status or authorize a new navigation pattern.

## Current architecture and finding

The four owner catalog routes are `products.vue`, `variants.vue`, `brands.vue`, and `categories.vue`. The first two are thin route wrappers around `ProductCatalogSurface.vue` and `VariantCatalogSurface.vue`. The latter two own their page markup and brand/category CRUD locally. All four use the default layout's `AppBar.vue` and `AppNavigationDrawer.vue`; the catalog hub at `/owner/catalog` owns the four section cards. `CatalogCsvDialog.vue` is already shared.

Products and Variantes use a compact `primary-light` card (`rounded-[20px]`, `p-4`), a small title, a decorative icon and description hidden at phone width, a full-width search row, a labeled 48 px filter button, and 48 px create/scan actions when enabled. CSV is in a labeled **Más** menu. Their layouts are similar but still duplicated; the owner Variantes wrapper explicitly sets `show-scan-button` to false, so a scanner button is not a required property of every catalog page.

Marcas and Categorías instead use separate `rounded-[28px]`, `p-5` cards with an always-visible 56 px icon and description. Their search field shares a row with icon-only CSV and add buttons, reducing search width. The buttons have no explicit accessible names in page markup. Each page has an active catalog tour whose first step targets its add button (`#tour-add-brand-btn` or `#tour-add-category-btn`), followed by form and submit targets. The category page also has a tree and flat search results. These local templates explain the UX-08/09 divergence. The archived backlog named only the product and variant surfaces as UX-08/09 evidence, which explains the apparent implementation scope; the source record does not establish why Marcas and Categorías were omitted.

UX-07 is a different kind of gap. Search and cart are app-bar actions on every default-layout page; the drawer exposes Escáner, Buscar productos, and Carrito. The logo routes home to the scanner. The owner catalog hub exists, but there is no normal Catálogo drawer item; owner navigation reaches it through the dashboard, and the drawer has a catalog route only inside tour routing. Thus the shared shell is the same on all four pages. A page-only Marcas/Categorías change cannot establish a consistent global-navigation fix. [ASSUMPTION] The desired remaining UX-07 behavior is a discoverable owner Catálogo destination from any catalog page; validate this in the phone review before changing the shell.

## Requirements

- **R1 — UX-07:** On each of the four catalog routes, owners can discover and reach scanner, product search, cart, and the owner catalog hub with the same documented navigation path. No destination depends on a tour or browser history.
- **R2 — UX-08:** Marcas and Categorías adopt the compact task-header hierarchy established by Productos and Variantes, leaving usable list or tree content above the fold at 320, 360, and 390 px.
- **R3 — UX-09:** Marcas and Categorías have a full-width local search row with an accessible name; CSV and create controls have visible Spanish labels or an equally clear accessible name and at least 48 px target height. Existing filtering, CRUD, and CSV operations still work.

## Constraints

- **C1:** Preserve the existing palette, role checks, routes, local search semantics, brand/category CRUD, category tree, CSV dialog behavior, and product/variant layouts.
- **C2:** Preserve catalog tour anchors `#tour-add-brand-btn`, `#tour-add-category-btn`, the associated form/submit targets, and the Variantes search tour target. Update tour copy if it still describes a `+` after the add control gains a text label.
- **C3:** Use `pnpm` for UI verification. Phone/browser and keyboard/assistive-input checks are human review gates (`hitl = true`).

## Design decision and build contract

1. **UX-07 — global navigation:** Product Owner should reconcile the story's current page-only `target_files` with this shared-shell finding. Verify the existing app-bar and drawer paths on all four routes. If the hub is not discoverable, add one owner-only **Catálogo** entry to the existing drawer, routing to `/owner/catalog`; keep app-bar search/cart and drawer scanner behavior. This requires `AppNavigationDrawer.vue` in the story's target files. Do not put scanner/cart duplicates in Marcas or Categorías and do not introduce bottom navigation as part of this ticket. [ASSUMPTION] A single owner drawer item is sufficient; the device review decides whether a more direct hub affordance needs a separate design decision.
2. **UX-08 — local header:** Adjust only the Marcas and Categorías header presentation to match the compact hierarchy: `rounded-[20px]` and `p-4`, `text-lg` title, phone-hidden decorative icon and description, and no extra spacer before the first task control. Keep the page-specific title and any useful desktop help text.
3. **UX-09 — local controls:** Put `searchQuery` in its own full-width row and give it an accessible name beyond placeholder text. Use a labeled 48 px **Más** menu for CSV and a labeled 48 px primary **Añadir marca** / **Añadir categoría** button, preserving `csvDialogOpen`, `openCreateDialog`, and tour target IDs. The create control can sit on its own row; fit and focus order take priority over identical placement to Productos/Variantes. Do not add filters or local scan controls that these entities do not use.
4. **Shared code:** Do not make a four-page catalog-header extraction a prerequisite. The current product/variant surfaces share a visual pattern but contain distinct state, filters, permissions, and tour behavior. Marcas/Categorías also own different list/tree and CRUD behavior. A cross-page component now increases regression surface without improving this narrow fix. Reuse the existing `CatalogCsvDialog` and visual contract. Consider a small presentational header component later only if these pages continue to drift after the focused changes.

Implement the three stories in their existing order, one developer session per story. UX-07 should be a shared-shell verification/change; UX-08 and UX-09 should be local Marcas/Categorías changes. Product Owner should update the story scope and acceptance text before Developer starts UX-07 because its present `target_files` omit the shared shell.

## External reference comparison

| Reference | Interaction fit | Latency and fault tolerance | Complexity and operational trade-off |
| --- | --- | --- | --- |
| [Material Design 3 app bars](https://m3.material.io/components/app-bars/) | Supports a compact page title with one or two essential actions; reinforces a short task header. | This is a layout reference, so no network latency or data-failure behavior is implied. Keeping the current route/actions avoids new service dependencies. | A full Material component adoption would add migration work; copying the hierarchy in existing Vuetify is smaller. |
| [Shopify Polaris index filters](https://shopify.dev/docs/apps/build/app-home/migrate-from-polaris-react/index-filters) and [page actions](https://shopify.dev/docs/apps/build/app-home/migrate-from-polaris-react/page-actions) | Compose visible search and actions; keep secondary actions in a labeled menu and let narrow layouts stack controls. | Its documented request cancellation/retry model is useful for data-heavy indexes, but these local brand/category searches need no new request or retry path. Existing CSV/CRUD handlers remain the failure boundary. | A reusable index framework would be excessive here; small page-local composition costs less, while preserving explicit labels and focus order. |

The latency/fault-tolerance comparison above is an architectural inference from the current client-side search and unchanged handler boundaries, not a measured performance result.

## Boundaries

No application source or ticket changes are part of this architecture review. The contract does not change the category tree, add/edit/delete behavior, CSV format, tour sequence, product/variant interactions, colors, or payment selector. A bottom navigation and a cross-app visual component library require separate approval.

## Done when

- **R1:** Product Owner has corrected UX-07 scope if needed; a reviewer can start on each catalog page and reach the four destinations using the same visible app-bar/drawer paths. Owner Catálogo access is verified without starting a tour.
- **R2:** At 320, 360, and 390 px, both local headers leave list/tree content visible and do not clip titles or controls; completed product/variant layouts still work.
- **R3:** Search can be focused and cleared, CSV import/export opens, and create dialogs open and save through a comfortably sized, labeled control on each page. Keyboard and screen-reader names are checked.
- Catalog tours still highlight the correct add control and advance through form and submit; brand/category CRUD, category tree, and existing CSV behavior are regression checked.
- Required device/browser review evidence is recorded, then the user can decide when to mark each story DONE.

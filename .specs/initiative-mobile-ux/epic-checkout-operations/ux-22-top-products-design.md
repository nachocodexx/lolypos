# UX-22 — Top products in shift reports

Status: IMPLEMENTED in UX-22 on 2026-11-28, pending human phone/browser review. Source: the user's request to show only configurable top-K **Productos más vendidos** (default K = 3) and open product analytics from a report row. UX-22 remains BUILT until user sign-off.

## Observed UI and meaning

- The report at `lolypos-ui/src/pages/owner/shifts/reports.vue` uses a narrow `max-w-md` column, `surface-light` cards with 24 px corners, purple/secondary tonal chips, and a section titled **Productos más vendidos**. It currently renders every `selectedReport.products` entry. Each entry is a **variant** row with product and variant names, units, and revenue; it is a plain noninteractive `div`.
- The existing settings page has a **Flujo de trabajo** card, a labeled graph-interval select, and a fixed **Guardar configuración** footer. This is the closest existing place for a report display preference.
- Product analytics already has an owner route at `/owner/products/:product_id/analytics`. The dashboard's top list uses rank badges and clickable cards, but goes to **variant** analytics. The report's current response type has `variant_id` and no `product_id`, so the implementation must first provide a reliable product ID. A product name is not a safe navigation key. This destination shows the product's current overall analytics, not metrics scoped to the selected shift.

## UX requirements

- **R1** (user's top-K request): Show at most K **distinct products** in the closed-shift report. Combine sold variants of the same product into one row before ranking by units sold. Default K = 3. [ASSUMPTION] Ties use the stable order supplied by the report contract so the list does not shuffle after refresh.
- **R2** (user's settings request): Put a labeled **Productos más vendidos en reportes** control in **Configuración → Flujo de trabajo**, beside the existing graph interval preference. Its helper says `Máximo de productos que aparecen en cada reporte de cierre.` Use the existing **Guardar configuración** action. The architect recommends an owner personal preference in `exploration`, default 3.
- **R3** (user's navigation request): Make the entire product row a semantic link to that product's analytics page. The link must use `product_id`, and returning to the report should restore the selected shift. [ASSUMPTION] Reuse the report page's existing `report_id` query handling to preserve selection across navigation.

## Layout and hierarchy

1. Keep the existing report section in its current position and keep the heading **Productos más vendidos**. Add a short, muted line such as `3 principales por unidades vendidas` only when the list has products. Do not add a second report-level settings control or an extra action bar.
2. Keep the `surface-light` outer card and `surface` inner rows. Each row shows a compact rank badge, a product name, a small chevron, then **units sold** and **revenue** on a second line. Use the existing secondary and primary tonal chip colors. Remove the variant subtitle from the grouped product row; it would imply one variant represents the whole product.
3. The row is a full-width `RouterLink`/anchor with a visible focus ring and hover/pressed feedback, at least 44 px high. Make the chevron an affordance inside the same link, not another nested button. Accessible name: `Ver analítica del producto {producto}, puesto {n}, {unidades} unidades vendidas`. The wording avoids implying that the destination is limited to this shift.
4. In settings, put one full-width integer input below **Intervalo de gráfica de ventas**. Label it `Productos más vendidos en reportes`, show `3` by default, use a numeric mobile keyboard, and put min/max guidance under the field. [ASSUMPTION] A bounded 1–20 integer range is sufficient for a compact report; the architect/product owner should confirm the exact bound before implementation. Do not allow 0 or decimals. Keep the existing fixed save footer.

## Screen states

| State | Report | Settings |
| --- | --- | --- |
| No closed reports | Keep the existing **Sin reportes de cierre** state; show no top-products card. | Show saved K or default 3 after preferences load. |
| Closed report, no sales | Omit the top-products card, as the current page does; no empty rank or dead link. | No change. |
| Loading | Keep the existing report skeleton; do not briefly show an unlimited list before K is ready. | Disable the K input and save until profile settings load; retain the last saved value during refresh. |
| Invalid input | No report change until a valid save. | Show inline error `Ingresa un número entero entre 1 y 20` under the input; do not submit. |
| Save/read error | Keep the last successfully saved K and current report visible. | Keep the typed draft, show a visible retryable error near the input or save footer; do not claim success. |
| Success | Recompute the visible top K without a page reload; preserve the selected report. | Show brief `Configuración guardada` feedback and the saved K after revisiting settings. |
| Product unavailable | Keep its rank/units/revenue readable. If an older report cannot resolve its nullable product ID from the same store, present the row as noninteractive with `Analítica no disponible`, not a broken link. | No change. |

## Phone and accessibility behavior

- At **320 px**, use one column: allow the product name to wrap to two lines and the two chips to wrap below it. Keep the rank badge and chevron visible; avoid a horizontal chip stack that squeezes the name. Long currency values must wrap or take their own line without horizontal scrolling.
- At **360 and 390 px**, retain the same hierarchy with more breathing room. At desktop width, the report remains its existing narrow centered column; do not stretch the rows into a table.
- The entire row is one keyboard focus stop. Enter activates the product analytics link; visible focus, touch feedback, and readable screen-reader text must not depend on hover. The settings control has a persistent visible label, numeric keyboard, associated helper/error text, and a save footer reachable when the phone keyboard is open.
- Keep the existing purple palette and semantics. No new color or icon system is needed.

## Boundaries

- This design does not change the other report cards, report calculations, dashboard's separate top-products list, product analytics page, or store/shift authorization.
- K controls how many products are **shown** in the report. It should not silently change the report's full sales totals or other categories.
- Product-level grouping and a reliable `product_id` are required for the requested navigation; clicking a variant row while claiming product-level top K would be misleading.

## Done when

- Default settings show K = 3; changing K, saving, revisiting settings, and reopening a report display the saved number of distinct products, or fewer if fewer sold. Units/revenue reflect all sold variants of each shown product.
- Each linked row opens `/owner/products/:product_id/analytics` for the named product, and Back returns to the selected shift report. Rows missing a usable product ID do not navigate incorrectly.
- At 320, 360, 390 px and desktop, long names and large amounts remain readable, row touch targets are at least 44 px, focus is visible, and the fixed settings footer remains usable with the mobile keyboard.
- Empty, loading, invalid K, save/read failure, successful save, and unavailable product states behave as specified above.

## Human visual verification — `hitl = true`

- [ ] On a 320 px phone, inspect a seeded report with more than three distinct products and multiple variants of one product. Confirm exactly three ranked product rows and no horizontal overflow.
- [ ] Repeat at 360 and 390 px, and desktop; check long product names, large revenue, wrapped chips, rank, and chevron.
- [ ] Change K to 1 and a larger valid number in Configuración, save, reopen the same report, and confirm the count and ranking update. Try 0, a decimal, and an out-of-range number; inspect inline error and unchanged saved value.
- [ ] Tap each row and use keyboard Tab/Enter or a screen reader. Confirm product analytics identity, focus indicator, 44 px target, and return to the selected report.
- [ ] Inspect zero-sale, loading, failed settings save/read, and missing-product states. Confirm the report is still understandable and no dead link is offered.
- [ ] Verify Android and iOS numeric keyboards do not cover the field/error or **Guardar configuración** action.

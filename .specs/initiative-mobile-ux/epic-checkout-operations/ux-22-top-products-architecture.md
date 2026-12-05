# UX-22 — Top products architecture

Status: IMPLEMENTED in UX-22 on 2026-11-28, pending human phone/browser review. Source: [UX-22 ticket](tickets.toml), [mobile design review](ux-22-mobile-review.md), [UX proposal](ux-22-top-products-design.md), and inspected report, settings, and analytics code. [ASSUMPTION] “top-K products” means distinct catalog products ranked by units sold in the selected closed shift, rather than the existing variant rows.

## Current path and decision

- `lolypos-ui/src/pages/owner/shifts/reports.vue` renders every `selectedReport.products` entry, each a variant row. The report generator already joins variants and products but groups/stores only `variant_id`, names, units, count, and revenue. The report API and UI type therefore lack a stable `product_id`. The existing destination is `/owner/products/:product_id/analytics`, which presents current overall product analytics rather than metrics limited to the historical shift.
- `lolypos-ui/src/pages/settings.vue` is **Ajustes personales** and saves a profile-backed `exploration` section through `/profile/me/settings`. Its **Flujo de trabajo** card is the current home of the chart interval. A profile setting follows this established contract and survives device changes. [ASSUMPTION] K belongs to the signed-in owner's personal profile, not to a store-wide policy.
- Keep the complete variant breakdown in saved shift reports and their API. Add a nullable `product_id` to each variant row; group those rows by product ID for the UI's top-products display. This preserves report totals, variant data, and old report documents. The UI displays at most K distinct products. Do not insert a per-user `$limit` into report generation.

## Requirements

- **R1** (user's 2026-11-28 top-K request): Show the first K distinct products in **Productos más vendidos** for the selected closed shift, ordered by summed `units_sold` descending, then summed revenue descending, then stable product ID ascending. Default K = 3. A product with several variants occupies one rank; show summed units and revenue.
- **R2** (user's settings request): Add `exploration.report_top_products_limit` to the existing profile settings contract and **Configuración → Flujo de trabajo** for owners, defaulting to 3 for existing and new profiles. [ASSUMPTION] Accept integers 1–20; reject other values with a 422 API response and inline UI validation. Save through the existing settings action and update the report without reloading it.
- **R3** (user's navigation request): Use a stable product ID to make each resolvable report product a semantic link to `/owner/products/:product_id/analytics`. A missing/deleted product relationship remains visible as a noninteractive row with a clear explanation.
- **R4** (existing historical reports): Read old report documents that have no `product_id`. Resolve their variant IDs in one store-scoped, read-only batch lookup per report page, only when needed. Never infer identity from names or rewrite historic reports.

## Constraints

- **C1** (existing report contract): Preserve the stored `products` variant rows, all report-wide totals, payment/category/brand/customer metrics, and existing report routes. `product_id` is additive and nullable in Python read model, Mongo serialization, API response, and TypeScript type. A legacy report may have an unresolved product when its variant was removed.
- **C2** (money and ranking): Group by nonempty product ID, not product name; sum units and monetary strings exactly, without binary floating-point drift in visible totals. Do not add variant `sales_count` values to claim a distinct product sale count; a sale can contain multiple variants. For unresolved legacy rows, keep each row as an individual visible item and do not merge by name. [ASSUMPTION] Their place in the top-K list follows the same unit/revenue ranking so the report remains usable.
- **C3** (authorization and navigation): Retain owner-only report and product analytics routes and current active-store authorization. Show the K control only to owners because other roles cannot open this report; the profile field still has a safe backend default. Build links only for valid same-store product IDs. Synchronize the selected `report_id` into the report route query as it changes so browser Back restores the chosen report after navigating to analytics. Destination copy must not claim it is shift-scoped.
- **C4** (settings compatibility): Existing profile documents and clients omit the new field; backend defaults to 3 on read. Keep current profile settings fields and patch semantics. Invalid K is rejected before persistence; a failed save leaves the prior preference active.
- **C5** (HITL): Unit/integration tests cover new and legacy reports, product grouping/ties, settings validation/persistence, and links. Phone/browser review at 320, 360, and 390 px plus keyboard focus and Back navigation remains `hitl = true`.

## Exact implementation contract

1. In `generate_report_use_case.py`, include `$v.product_id` (or the joined `$p._id`) in the existing product aggregation key/project, then carry `product_id: str | None` through `ProductBreakdown`, report repository `_to_doc`/`_from_doc`, API schema and mapper, and `ShiftReportProduct`. Preserve all current fields. Do not limit the generated breakdown.
2. Keep `MongoShiftReportRepository(report_collection, variants_collection=None)` compatible with its existing background writer. The API dependency passes the variant collection. In `get_by_shift_id` and `list_by_store`, if any row lacks `product_id`, batch the distinct nonempty variant IDs across the fetched reports into one `product_variants` lookup filtered by the report's store ID. Fill only in-memory response rows; leave the report document untouched. A missing variant yields `product_id = null`. New reports need no extra lookup.
3. Add the profile preference to identity domain `ExplorationSettings`, Mongo document defaults, API/current-user DTOs, response schema, UI `ProfileSettings`, settings clone/default/store initialization, and the owner-only control in the settings form. Validate integer 1–20 in the API patch boundary and form before save. Do not add a store setting or report endpoint parameter.
4. In the report page, derive a product-level view from variant rows with resolved IDs, exact decimal revenue sums, deterministic ordering, then slice to the validated preference. Preserve the current report card location and follow [UX design](ux-22-top-products-design.md). Keep unresolved rows readable and disabled. Update the report route's `report_id` query when the user selects another report; linked rows use the existing product analytics route.
5. Verify profile round-trip/default/invalid input, fresh report product ID, legacy batch enrichment, missing variant, same-store scope, two variants of one product counting as one, tie order, K changes without report refetch, and report selection restoration. A focused API integration test should prove report list and single-report endpoints preserve the additive field.

## External reference comparison

These are design inferences applied to this repository, not measured LolyPos benchmarks.

| Reference pattern | Latency | Fault tolerance | Complexity | Operations |
| --- | --- | --- | --- | --- |
| [MongoDB `$topN`/`$sort` + `$limit`](https://www.mongodb.com/docs/manual/reference/operator/aggregation/topn/) | A server-side K can reduce a live query's output; a new setting or K requires a query or rebuilt snapshot. | Saved top-N would discard lower-ranked report rows needed when K increases. | Low for a one-off live query, but conflicts with a complete immutable shift report and per-user K. | Requires query/pipeline changes and operational care for aggregation cost. |
| [Grafana display transformations](https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/query-transform-data/transform-data/) | Sort/limit after retrieval changes the displayed list immediately; the full source result is already loaded. | Changing K does not destroy the underlying result; a display error leaves source data intact. | A small view transformation fits the current saved report. | No new report regeneration or API parameter; the existing report payload remains complete. |
| [Shopify product vs variant sales reports](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/sales-report) | Product grouping is a local projection of existing variant-level rows in LolyPos. | Stable IDs avoid name-based merges when labels change. | Explicit product/variant distinction matches the requested heading. | Keep both granularity levels in the source report, display product ranks only in this card. |

The recommended path is the complete saved report plus a product-level UI projection, with additive IDs and legacy enrichment. It adds no per-user report generation and one conditional read for old report pages.

## Boundaries

- No change to dashboard top-products ranking, catalog product/variant detail pages, analytics aggregation/window, report revenue formulas, other report cards, or backend shift authorization.
- K limits visible rows only; it does not alter saved report contents or historic metrics. No data migration or report rewrite is required.
- This architecture pass changes only `.specs/`; source implementation follows an approved UX-22 ticket.

## Done when

- On a report with more than three distinct products, the default shows exactly three ranks. Two variants of one product occupy one rank with accurate combined units/revenue; K = 1 or another valid 1–20 value changes the visible count after save/revisit. Empty reports keep their current empty state.
- The new report API includes product IDs. Old saved reports load without schema errors; one store-scoped batch read resolves available variant relationships. Missing relationships retain a readable non-link row.
- Every linked row opens the corresponding owner product analytics route. Selecting a different report, opening analytics, and using Back restores that report selection; a store switch cannot link into another store's product.
- Settings reject zero, fractions, negative values, and values above 20 without changing the saved preference. Automated checks and the UX design's phone/accessibility checklist pass before user marks UX-22 DONE.

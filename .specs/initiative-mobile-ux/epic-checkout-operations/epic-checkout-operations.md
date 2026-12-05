# Checkout and adjacent operations

Status: DONE. All stories were marked DONE by explicit user request; the epic closed on 2026-11-28. Source: [UX-15 and UX-17–22](../../mobile-ux-backlog.md), the user's 2026-11-26 cart findings, and [checkout stock refresh architecture](arch-spine.md).

## Requirements
- **R1** (initiative R4, UX-15, UX-17–19): Payment methods, checkout button, cart quantity/remove controls, and customer choices are usable and semantic.
- **R2** (initiative R4, UX-20–22): Customer/expense dialog transitions, staff fields, and shift/report metrics fit phone workflows.
- **R3** (user's 2026-11-26 UX-18 finding and clarification): The cart disables its `+` button when the stock already shown for an item cannot cover one more sale quantity, including shared product inventory consumed by packs and sibling variants.
- **R4** (user-approved checkout [stock refresh architecture](arch-spine.md), UX-23): Opening a nonempty cart and using its labeled refresh action read current active-store stock for all cart items, updating their stock messages and `+` states without changing quantities.
- **R5** (user's 2026-11-28 UX-22 request; [architecture](ux-22-top-products-architecture.md) and [UX design](ux-22-top-products-design.md)): The shift report displays the owner's configurable top K distinct products (default 3) and links resolvable rows to product analytics.
## Constraints
- **C1** (initiative C3): Keep the working payment select; the four-button proposal is settled and closed.
- **C2** (initiative C2): Device, keyboard, and payment end-to-end checks are HITL.
- **C3** (user clarification and existing cart behavior): Keep the current cart-item stock message, `−` and remove controls, and checkout-time inventory validation. Use the existing stock state and increment helper for the button's disabled state.
- **C4** (UX-23 architecture): Reuse the current inventory GET and product/variant scope mapping; preserve cart quantities, prices, and checkout validation. Avoid applying results from an earlier active store or removed cart item.
- **C5** (UX-22 architecture): Keep full saved variant breakdown and report totals; add nullable product identity, preserve older reports with store-scoped enrichment, and keep the owner-only report and analytics routes. K is a display preference in the owner's profile. Phone and keyboard review remain HITL.
## Boundaries
- Do not replace the payment selector or change payment semantics as part of migration.
- UX-18 covers the cart `+` button state and the original touch-target review. New inventory requests, cart-store quantity rules, catalog entry flows, and backend inventory policy are outside this story.
- UX-23 covers cart-only stock revalidation. Event-status endpoints, polling, browser-page reload, and pull-to-refresh gestures are outside this build.
- UX-22 top K does not change dashboard rankings, product analytics time scope, report calculations, or saved report row count. [ASSUMPTION] K is a positive integer from 1 through 20; distinct products rank by combined units, revenue, then ID.
## Done when
- Each source UX observation is checked against current code and device behavior and user marks stories DONE.
- For UX-18, the existing cart-item stock message remains visible. When that item's known stock cannot cover another increment, `+` is disabled, including at zero stock and when packs or sibling variants consume shared stock. The button becomes available again if the cart quantity drops below the known limit. `−` and remove remain usable. A phone review confirms the state and comfortable touch targets. Checkout keeps its current stock validation.
- For UX-23, entering a nonempty cart with an active store and tapping **Actualizar existencias** each recheck stock for its distinct inventory scopes. The button sits below the customer selector and above the first item, has visible loading and retry feedback, and does not change quantities or the checkout footer. Shared inventory siblings update together; failure leaves the cart intact; an old-store response cannot replace current-store stock. A phone review checks the layout and the restock-then-return flow.
- For UX-22, the settings page saves an owner-only K with default 3 and validates 1–20. The report groups variants into distinct products, shows at most K ranked rows, and links each resolved product to its overall analytics. Legacy reports remain readable; one scoped lookup fills missing product IDs when possible. Browser Back restores the selected report. The [design checklist](ux-22-top-products-design.md) is reviewed on phones before user DONE sign-off.

## UX-15 closure

- On 2026-11-26, the user explicitly marked UX-15 DONE. Previous user review confirmed that the existing selector can switch methods. Separate phone, keyboard, cash/exact-amount, and review-step evidence was not recorded with this sign-off. The working selector stays; no four-button replacement is planned.

## UX-17–20 review

- On 2026-11-26, the user tested UX-17, UX-19, and UX-20 and explicitly marked them DONE. The checkout button is the visible action; customer search choices and dialog transitions were accepted by user review. The tour's old checkout-button wording is recorded in deferred work.
- On 2026-11-26, the user reported that cart `+` can raise quantities above stock, then clarified that the existing item-level stock message should remain and only `+` should be disabled when no more stock is available. The cart button now uses `cartStore.wouldExceedStockAfterIncrement`, which accounts for shared inventory. UX-18 was BUILT pending phone review.
- On 2026-11-27, the user tested the cart controls and stock-disabled `+`, confirmed they work well, and marked UX-18 DONE.

## UX-21 design review

- On 2026-11-27, the user requested a proposal focused on the **Agregar integrante** dialog before considering any wider design initiative, then authorized implementation. The [staff create dialog proposal](ux-21-staff-create-dialog-proposal.md) keeps its purpose icon in a compact header and gives the form full width on phones. The [UX-21 build plan](story-ux-21-plan.md) records the implemented layout, validation, keyboard behavior, and checks. The user explicitly marked UX-21 DONE on 2026-11-27; separate Android/iOS keyboard and phone-width evidence was not recorded with that closure.

## UX-22 review

- The [mobile design review](ux-22-mobile-review.md) records current metric layouts and device checklist. On 2026-11-28, the user requested configurable top-K products and product-analytics links before marking UX-22 DONE. The [architecture](ux-22-top-products-architecture.md) and [UX design](ux-22-top-products-design.md) define the implementation contract; [the build plan](story-ux-22-top-products-plan.md) records the implementation and test evidence. DEMO-02 was marked DONE by the user for realistic review data. The user explicitly marked UX-22 DONE on 2026-11-28; separate phone, keyboard, and browser review evidence was not recorded with this sign-off.

## UX-23 build

- On 2026-11-26, the user approved the cart-only stock refresh proposal. Cart entry and active-store changes now recheck inventory; a labeled button below the customer selector can repeat the check. The cart store updates only `current_stock`, groups shared stock by product, preserves cart quantities after failure, and ignores late responses for another store or removed item. UX-23 is BUILT after UI tests, type-check, and build. The actual restock timing and phone layout remain for human review.
- On 2026-11-27, the user tested the cart stock refresh, confirmed it worked well, and marked UX-23 DONE.

## Retrospective (2026-11-28)

- All checkout operations stories are DONE by explicit user sign-off. UX-22's phone, keyboard, and browser checklist remains without separately recorded evidence; its DONE status records the user's decision, not a claim that those checks were independently witnessed.
- The UX-18/UX-23 implementation follows the [cart stock refresh architecture](arch-spine.md): the cart reuses the existing inventory read on entry and through **Actualizar existencias**, recalculates the known-stock `+` state, and preserves quantities. No event-status endpoint or polling was introduced for this flow.
- The UX-22 implementation follows the [top-products architecture](ux-22-top-products-architecture.md): the owner profile stores K, report variant rows and totals remain complete, product IDs are additive, legacy rows resolve through a store-scoped lookup, and ranked product rows link to analytics. The final review also made cached-profile refresh failures detectable and restored report selection across older report pages, Back, and Refresh. These are refinements within the documented boundaries; no material architectural drift was found.

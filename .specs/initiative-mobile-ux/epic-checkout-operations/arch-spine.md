# Checkout cart stock refresh — architecture review

Status: PROPOSED, revised on 2026-11-26 to match the user's simpler cart-only refresh request. UX-18 remains BUILT pending this verification gap and user sign-off. This review changes no application code or ticket status.

## Simple explanation

The cart keeps the stock number it last saw. When the owner reopens the cart, the cart should ask the server for the current number for its own items. A visible **Actualizar existencias** button should let the user ask again without reloading the whole app. The stock message and `+` button then recalculate automatically; the number of items already in the cart stays the same.

Example: the cart has one bottle and stock is one, so `+` is disabled. The owner records five more bottles and returns to the cart. The cart checks inventory. If the server now reports six, the cart shows five more available and enables `+`. If the server still reports one, the restock may still be processing; the owner can tap **Actualizar existencias** a few seconds later. No new inventory endpoint is needed.

## What the code does today

- `lolypos-ui/src/stores/cart.ts` stores `current_stock` with cart items in session storage. Its existing private `refreshStock(storeId)` fetches one inventory record per product or variant scope and updates `current_stock`, but only `createSale` calls it. The cart page has no entry refresh. `wouldExceedStockAfterIncrement` and the item message already react to `current_stock`.
- `lolypos-ui/src/App.vue` and `src/layouts/default.vue` use plain `<router-view />` with no `KeepAlive`. The cart page can start a stock read when it mounts after navigation. The installed Vuetify package also contains `VPullToRefresh`, so a drag gesture can call the same action if its scrolling behavior works on the target phones.
- A restock POST creates a `PENDING` inventory event. The background processor applies it later; its default interval is 30 seconds. The existing inventory screen already says the count updates after processing. An immediate cart read may therefore still return the old number. The sale action already rechecks stock before posting.

## Requirements

- **R1** (user's 2026-11-26 cart finding): On each visit to a nonempty cart, read current stock for its items from the active store and recalculate the existing item message and `+` disabled state.
- **R2** (user's cart-only refresh request): Provide one visible **Actualizar existencias** action for the whole cart that repeats that stock read without refreshing the browser page or clearing the cart. [ASSUMPTION] Put it below the optional customer selector and above the first cart item; a pull gesture can be added after device review.
- **R3** (existing inventory model): Fetch product scope for shared inventory and variant scope otherwise; apply one shared count consistently to sibling variants and packs.

## Constraints

- **C1** (existing inventory and sale flow): Use the current inventory GET and keep checkout's stock validation. Do not add the restock amount to the cart before the server applies it.
- **C2** (existing cart behavior): Preserve item quantities, prices, the stock message, `−`, remove, and the current `+` rule. Only the stored stock number changes after a successful read.
- **C3** (store-scoped data): Ignore a response from the previous store after a store switch; avoid overlapping refreshes for the same cart/store.
- **C4** (backend processing delay): A successful refresh means the latest inventory snapshot was read, not that a just-recorded restock has finished. A later manual refresh must be possible.
- **C5** (AGENTS.md): Phone/browser checks remain HITL; only the user marks a story DONE.

## Placement on the cart screen

Place one full-width, secondary outlined **Actualizar existencias** button inside `main#tour-cart-items`, immediately after the optional customer block and before the `v-for` item list. It scrolls with the items and appears only when the cart has items. Give it a refresh icon, a visible label, and at least a 44 px touch target; show its loading state in the button and any refresh error directly below it. Keep the fixed footer for the total and **Continuar al cobro**.

```text
Añadir cliente (opcional)
[ ↻ Actualizar existencias ]
────────────────────────────
Producto A     stock / − 1 +
Producto B     stock / − 2 +
...
[ Total · Continuar al cobro ]
```

This is a single action for all cart items, including shared-stock siblings. At 320 px the full-width label fits without sharing a row with quantity controls. [ASSUMPTION] A visible button at the top of the list is easier to find than an icon in the global app bar; confirm the spacing on a phone.

## Recommended implementation contract

1. Expose the cart store's existing `refreshStock` logic as a callable action with loading and error state. Reuse its grouping by product or variant scope. Keep `createSale` using the same fresh-stock check.
2. On cart page entry, call that action when the cart is nonempty and an active store exists. Repeat when the active store changes while the page is open. Do not reload the route or browser. Ignore a late response tied to a previous store or stale cart contents.
3. Put the labeled **Actualizar existencias** button in the placement above. It calls the same action, shows loading while requests run, and can be retried if a request fails. Keep the old item quantities and stock display if a request fails, with a clear error directly below the button. On success, update `current_stock`; Vue's existing reactive message and `+` state then update.
4. [ASSUMPTION] Start with the visible button. The installed `VPullToRefresh` can later wrap the cart's scroll area and call the same action on `load`, but keep the button for keyboard access and discoverability. Test the gesture against cart scrolling and browser pull-to-refresh on Android and iOS before enabling it.

The Product Owner should create one small follow-up story in the checkout epic for this cart-only refresh, after UX-18. Keep UX-18 BUILT until the refreshed cart is reviewed and the user signs off. The earlier UX-18 build covered the known-stock `+` state.

## Reference architecture comparison

These are external design patterns, not dependencies to add. The fit for LolyPos is an inference from the inspected code.

| Reference | Latency | Fault tolerance | Complexity and operational trade-off |
| --- | --- | --- | --- |
| [TanStack Query refetch on mount](https://tanstack.com/query/latest/docs/framework/vue/guides/important-defaults) | A route read starts when the view opens; the result arrives after one inventory request. | A failed request can leave old data visible and expose retry. | Matches the cart-entry check. Implement the behavior with the existing Pinia action instead of introducing a second cache library. |
| [SWR revalidation](https://swr.vercel.app/docs/revalidation) | Mount, focus, or a user action can trigger another read; the view sees a later server result after that read. | Manual revalidation provides recovery after an offline or failed read. | A visible button plus cart-entry read supplies the relevant behavior without permanent polling or another dependency. |
| [Chrome pull-to-refresh behavior](https://developer.chrome.com/blog/overscroll-behavior/) | A drag starts a request only when the user performs it. | The gesture needs a visible failure and retry state. | Browser overscroll and nested scroll containers need phone checks. The installed Vuetify `VPullToRefresh` avoids writing gesture recognition, but the labeled button is the simpler first control. |

## Boundaries

- No event-status endpoint, event polling, WebSocket, new data-fetching package, browser-page reload, or stock request on every `+`/`−` tap is part of this proposal. The earlier event-status design is superseded for this reported flow.
- A cart left open on another device does not receive live changes automatically. Returning to the cart or tapping **Actualizar existencias** checks again. [ASSUMPTION] This matches the owner's described return-to-cart flow.

## Done when

- With an item already in the cart, a processed per-variant restock appears after reopening the cart or tapping **Actualizar existencias**; the message and `+` state agree with server stock and the cart quantity is unchanged.
- A shared product restock updates all affected cart variants, including packs. A store switch cannot apply an earlier store's response to the new store.
- If the owner returns before the background processor applies the restock, the old server count remains visible; a later manual refresh picks up the new count. A failed read preserves the cart and offers a clear retry.
- Automated checks cover cart stock refresh, shared scope, request failure, and a store-switch race. A phone review at 320, 360, and 390 px checks the full-width button below the customer selector, its error/loading states, the first visible cart item, and the existing checkout footer. If pull-to-refresh is included, Android and iOS scrolling/gesture behavior is reviewed. Checkout's existing stock validation still passes.

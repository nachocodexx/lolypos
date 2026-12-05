# UX-23 — Refresh cart stock on entry and request

Status: BUILT on 2026-11-26. Source: [UX-23 ticket](tickets.toml) and [checkout stock refresh architecture](arch-spine.md). Track: One Session, one cart-only capability. Phone review remains open.

## Files and interface

- `lolypos-ui/src/stores/cart.ts`: Expose a UI stock-refresh action that reuses the checkout inventory GET grouping, with loading/error state, duplicate-request handling, and guards against store switches or removed items. Keep sale validation and cart quantities intact.
- `lolypos-ui/src/pages/shoppingcart.vue`: Refresh on entry and active-store change. Place one full-width **Actualizar existencias** button below the optional customer selector and above the first cart item, with loading and retry error feedback. Keep the fixed checkout footer and item controls.
- `lolypos-ui/src/stores/__tests__/cart.test.ts`: Cover a refreshed per-variant limit, shared siblings/packs, failed lookup and retry, and a store-switch race.
- `.specs/backlog/tickets.toml`, the checkout epic board/spec, and this plan: Record the build result as BUILT after checks; retain `hitl = true` for phone review.

No API route, inventory mutation, new dependency, browser-page reload, or pull gesture is part of this story.

## Verification

1. Run focused cart tests, full UI Vitest suite, `pnpm run type-check`, and `pnpm run build-only`.
2. Review the cart template for button placement, visible loading/error states, and preservation of the stock message, `+` rule, customer selector, and footer.
3. Leave phone checks for the user: 320, 360, and 390 px; processed restock, still-pending restock followed by manual refresh, shared inventory, and failure/retry. Only the user marks DONE.

## Existing workspace state

The UI subrepository has pre-existing uncommitted changes in the target files. Apply focused edits without resetting them.

## Walkthrough and results

- `src/stores/cart.ts`: `refreshCartStock` now reuses the existing grouped inventory GET. It exposes loading and retry error state, deduplicates a repeated request for one store, cancels a request on route exit/cart clear, and ignores results from a previous store or removed item. `createSale` still uses the same inventory check before sale submission. A successful refresh changes `current_stock` only.
- `src/pages/shoppingcart.vue`: A full-width, outlined **Actualizar existencias** button appears below the optional customer selector and above the item list. The cart rechecks on entry and active-store change. Loading appears on the button and a failure appears beneath it; the current message and `+` rule react to the refreshed stock.
- `src/stores/__tests__/cart.test.ts`: New tests cover a delayed restock followed by another refresh, shared packs/siblings with one GET, failure and retry, an old-store response, duplicate taps, and a removed item.
- Verification: focused cart suite 31 passed; full UI suite 175 tests across 16 files passed; `pnpm run type-check` passed; `pnpm run build-only` passed. Full Vitest emitted happy-dom abort messages during teardown while exiting successfully; type-check reported a Volar rootDir notice, and build reported Browserslist age/plugin timings.
- Remaining HITL check: on a phone at 320, 360, and 390 px, confirm the button is easy to reach, first item and checkout footer remain readable, a processed restock updates the message and `+` state after cart entry, and a still-pending restock appears after a later manual refresh. Only the user marks DONE.

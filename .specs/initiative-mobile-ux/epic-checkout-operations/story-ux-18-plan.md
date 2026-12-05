# UX-18 — Cart touch targets and stock-disabled +

Status: BUILT on 2026-11-26. Source: [UX-18 ticket](tickets.toml) and [checkout epic](epic-checkout-operations.md). Human phone review remains open.

## Scope and files

- `lolypos-ui/src/pages/shoppingcart.vue`: Include the existing `cartStore.wouldExceedStockAfterIncrement(item)` result in the `+` button's disabled expression. Keep the stock message, current touch-target classes, `−`, remove, and checkout flow as they are.
- `lolypos-ui/src/stores/__tests__/cart.test.ts`: Verify the helper returns the expected button state at the per-variant limit, after reducing quantity, and when shared packs and sibling variants consume stock.
- `.specs/initiative-mobile-ux/epic-checkout-operations/tickets.toml` and `.specs/backlog/tickets.toml`: Mark UX-18 BUILT after verification; retain `hitl = true` until the user signs off on phone behavior.

## Interface and behavior

No new API, store action, inventory request, or component interface. The `+` button remains enabled when stock is unknown, matching the approved known-stock scope. When the current cart stock cannot cover one more item, Vuetify receives `disabled = true`, preventing the `+` click. Quantity reduction can make it available again.

## Verification

1. Run the focused cart Vitest file, then the full UI Vitest suite, `pnpm run type-check`, and `pnpm run build-only`.
2. Inspect the template to confirm the existing stock message and 44 px quantity/remove targets remain, while only `+` gains the stock condition.
3. Human review remains: verify the disabled state and touch targets on a phone with zero stock, an exact stock limit, and shared inventory. Only the user marks the story DONE.

## Existing workspace state

The UI subrepository has pre-existing uncommitted changes, including the cart page and cart tests. Apply focused edits without resetting unrelated work.

## Walkthrough and results

- `shoppingcart.vue`: `+` now combines the existing `processingOrder` disabled state with `cartStore.wouldExceedStockAfterIncrement(item)`. The cart-item stock message and the 44 px quantity/remove controls remain as inspected. `−` and remove keep their existing conditions.
- `cart.test.ts`: new tests exercise the helper at the per-variant limit, after decreasing quantity, at zero stock, and with shared packs and sibling variants. No cart-store action or API behavior changed.
- Focused cart suite: 26 tests passed. Full UI suite: 170 tests across 16 files passed; happy-dom logged abort messages during teardown, with exit code 0. `pnpm run type-check` passed with a Volar rootDir notice. `pnpm run build-only` passed with Browserslist age and plugin-timing notices.
- Remaining human check: on a phone, verify `+` is disabled when known stock is exhausted, re-enables after reducing quantity, and has a comfortable touch target; check zero stock and shared packs/siblings. The user decides when to mark UX-18 DONE.

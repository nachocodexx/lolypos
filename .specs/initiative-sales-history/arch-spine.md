# Sales history architecture spine

Status: APPROVED product rules with DRAFT implementation details, 2026-11-30. No source code was changed. Scope: store sales search, authorized detail, cancellation (`cancelación`), and return (`devolución`). The [initiative requirements](initiative-sales-history.md) use stable R1–R6 and C1–C7. Existing [notification catalog](../initiative-notifications-platform/arch-spine.md) already lists `sale.completed`, `sale.returned`, and `sale.canceled` as DRAFT.

## What exists today

| Area | Code evidence | Practical gap |
| --- | --- | --- |
| Sale | `lolypos/src/lolypos/contexts/sale/domain/sale.py`, `application/use_cases.py`, `api/router.py` | Sale stores `store_id`, `shift_id`, `worker_profile_id`, optional `customer_id`, immutable line prices, payment, invoice/folio, and status. API can create, get by ID, list by shift, get receipt, and void. No store-wide filtered search or return command. |
| Persistence | `sale/infrastructure/repository.py`, `documents.py`, `lolypos/src/lolypos/db/__init__.py` | Mongo repository has `list(filters, skip, limit)` without stable sort; indexes cover store+shift and global created_at only. A line stores variant ID/SKU, scope, and pack size, but no product ID/name snapshot. |
| Void | `sale/domain/sale.py`, `application/use_cases.py`, `api/guards.py` | `void()` marks `VOIDED`, records actor, voids invoice, and emits compensating stock events; credit charge compensation follows. The API grants void to owner/manager through `STORE_ACTION_SALE_VOID`; worker has no void action. No refund payout or append-only action history is recorded, and a refunded sale is not explicitly barred from void. |
| Inventory | `inventory/domain/inventory_event.py`, `inventory/infrastructure/repository.py`, `lolypos/src/lolypos/api/deps.py` | Stock changes are pending events applied later. Existing void adds full item quantity using stored scope and `units_per_pack`. Its adapter creates per-item event IDs without an adjustment-line idempotency key, so a retry after partial failure needs stronger dedupe. |
| Shift and reports | `shift/application/use_cases.py`, `generate_report_use_case.py` | Shift closes to a snapshot/report; completed-only sales drive revenue, payment methods, and cash expected. No refund cash outflow exists. Voiding after a report can make a regenerated report disagree with the original; marking a returned sale `REFUNDED` would drop it from current completed-only queries. |
| Authorization | `sale/api/router.py`, `api/guards.py`, `shared/domain/authorization.py` | `GET /sales/{id}`, `/sales/{id}/receipt`, and `/sales/shift/{id}` use authentication only; they lack the sale/shift store guard used by void. These read routes need server authorization before becoming history/detail links. |
| UI | `lolypos-ui/src/stores/cart.ts`, `src/pages/shoppingcart.vue`, `src/pages/notifications.vue`, `src/types/lolypos.ts` | Checkout creates a sale and fetches a receipt. Cart store has `voidSale`, but there is no sales-history/detail page. Inbox taps currently route to product/variant only. UI status unions use lowercase spellings while backend enums serialize uppercase; normalize at the API boundary. |

These are code observations, not claims that refunds, historical search, or sale notification navigation work today.

## External reference comparison

| Reference | Latency | Fault tolerance | Complexity | Operations lesson |
| --- | --- | --- | --- | --- |
| [Shopify returns lifecycle](https://shopify.dev/docs/apps/build/orders-fulfillment/returns-apps) and [order cancellation](https://help.shopify.com/en/manual/fulfillment/managing-orders/canceling-orders) | A return can take several steps: approve, inspect, choose restock, and refund. Cancellation can refund now or later. | Separate states and an order timeline preserve what happened when refund or restock is incomplete. | More states and staff decisions than one `VOIDED` flag. | Keep refund and stock disposition explicit; a canceled/returned sale must not imply money or stock moved automatically. |
| [Square Refunds API](https://developer.squareup.com/reference/square/refunds/refund-payment) | One request can record full or partial refund, including cash/external payments. | Required idempotency key and bounded refundable amount protect retries and over-refunds; optional payment-version token detects races. | Payment refund is a separate operation from inventory and sale-history presentation. | Use one operation ID, remaining-refundable checks, and explicit external-payment confirmation; do not infer a refund from a changed sale status. |
| [MongoDB range pagination guidance](https://www.mongodb.com/docs/manual/reference/method/cursor.skip/) | Indexed range query remains responsive as history grows; deep `skip` scans earlier results. | Stable sort plus a unique tie-break prevents duplicate or missing rows on equal timestamps. | Cursor encoding/filter validation adds some API work. | Prefer a store-bound keyset cursor to the repository's current unsorted `skip`. |

**Recommendation:** Keep a simple, indexed sales read model and an append-only adjustment history. A return/cancel command writes a durable action and its financial/stock effects; the UI presents their separate states. This borrows Shopify's separation of refund/restock and Square's idempotency without adding a payment gateway. The reference systems illustrate patterns; they do not define LolyPos policy.

## Search and filter contract (R1, C2, C7)

Proposed API: `GET /api/v1/stores/{store_id}/sales?customer_id=&product_id=&variant_id=&from=&to=&status=&worker_profile_id=&limit=&cursor=`. UI labels are **Cliente**, **Producto**, **Fecha**, **Estado**, **Cajero**. The active store is required; any active store member may read its sales under POS-09. For workers, the UI sales list defaults to the current/open shift. Never query all stores and filter in the browser.

- Filters are combined with AND. Client is exact `customer_id`; cashier is exact `worker_profile_id`; status is a controlled enum; date is a store-local range converted by the server to UTC `[from, to)` to avoid missing end-of-day rows. UI can resolve client/product names through store-scoped autocomplete, then send IDs. Do not run arbitrary regex against sales.
- Product filter is a sale-line match. For existing rows, use `items.variant_id` and a store-scoped variant lookup for a product; for new rows, snapshot `product_id` and display name/variant name at sale time. `[ASSUMPTION]` Backfill historical product IDs where a trustworthy catalog mapping exists; if a variant was deleted and no mapping remains, clearly show that those legacy rows cannot be found by product filter, while sale ID/folio and date search still work. Do not pretend a renamed current product name was the historic sale name.
- Server returns compact rows: sale ID, folio, timestamp, client/cashier display snapshot or safe fallback, item count, original total/currency, derived status, and adjustment summary. Detail fetch is separate. `[ASSUMPTION]` Default latest 30 days, 25 rows; maximum 100 per request. A response returns `items`, `next_cursor`, `has_more`; exact total count is optional to avoid an expensive query.
- Normalize/create a UTC BSON date projection for sortable `created_at_utc` while preserving current API `created_at`. Sort newest first by `(created_at_utc DESC, _id DESC)`; cursor is opaque, signed or validated against store/filter/sort and encodes the last pair. Use a strictly older pair on next page, request `limit+1`, and reject cursor/filter mismatch. This design follows the MongoDB range-pagination guidance linked above.
- Add measured indexes such as `(store_id, created_at_utc DESC, _id DESC)` and equality-prefixed variants for `customer_id`, `worker_profile_id`, `status`, and `items.variant_id`/product ID. Check `explain` on representative combinations; avoid assuming one index covers every five-filter combination. Query is always bounded to an authorized store/date range.

## Detail and permission contract (R2, R5, C1, C2)

- UI routes: `/sales` for list and `/sales/:sale_id` for detail, with a store-context check on entry and browser Back returning to preserved filters. Use the existing receipt endpoint only after applying the same sale-store authorization. Backend may retain `GET /sales/{sale_id}` for compatibility but must add the guard; list/detail must recheck current store membership, not a role cached when the notification arrived.
- Show original folio, items and locked prices, payment method/amount, client/cashier, original shift, current derived state, each return/cancellation event with actor/reason/time, stock disposition, and refund status. A deleted product displays the SKU and stored snapshot rather than failing the page. Do not expose credentials or full card data.
- Owner and manager can list/detail all sales in their active store and execute return/cancel. Any active worker assigned to the store may read its sales but cannot execute adjustments; the UI worker list defaults to current/open-shift sales. An authorized notification may navigate directly to same-store sale detail after the server rechecks current membership. Keep separate `sale:read` and `sale:adjust` server actions. The existing owner/manager `store:sale_void` is a starting permission, not proof that get/list/receipt are safe. Story 1 (`SALES-01`) adds guards to the existing get/receipt/shift-list routes before any history UI uses them.
- `sale.completed` notification targets owner/manager per the current spec. Both must be able to open this detail. `sale.returned` and `sale.canceled` remain owner-only per NOTIF-05; a manager who performed an adjustment may still see the sale through normal store permission. A notification carries a sale ID and store ID, never a trusted route supplied by the client. If access was revoked or the sale is unavailable, show the authorized in-app notice detail fallback; do not leak the sale.

## Return versus cancellation (R3, R4, C1, C3–C5)

| Operation | Proposed rule | Stock | Money and shift | Sale and audit |
| --- | --- | --- | --- | --- |
| **Cancel / cancelación** | Entire still-completed sale only, same open original shift, before handoff, and no previous return. Cannot cancel a partial return or void twice. | Reverse every sold line using stored scope and pack size; goods already handed over must instead use return. | Record the reversal/refund separately. Cash originally received and cash paid back both appear in the original shift's cash movement ledger, net zero; card/transfer refund stays pending until external confirmation. Reverse any credit charge once. | Preserve original sale/receipt and append a `canceled` action with reason, actor, timestamp, original shift, and operation ID. Derived status `VOIDED`; invoice status follows existing void behavior subject to fiscal review. |
| **Return / devolución** | After handoff or after original shift close; allow selected item quantities, at most remaining unreturned quantity. Full return is all remaining units. A reason is mandatory. | Each returned line requires an explicit saleable toggle. Emit a positive inventory event only for units confirmed saleable, using the original variant/product pool; nonsaleable units remain out of stock. | Refund only the authorized returned value; cash payout completes immediately in the currently open processing shift, even if the sale came from a closed shift. Card/transfer refund stays pending until external confirmation is recorded. Reverse matching customer credit debt without paying out uncollected money. | Keep immutable original lines and append a `returned` action per operation. Derived status `PARTIALLY_REFUNDED` until all units/amount are returned, then `REFUNDED`; no automatic invoice void on partial return. Multiple returns remain visible. |

`SaleStatus` currently has `COMPLETED`, `VOIDED`, and `REFUNDED`; a partial-return state and a separate refund settlement state are new work. Original `Payment.amount` remains the historical collected amount. Compute remaining refundable units and value from original sale less committed adjustments. For discounts/tax on partial lines, `[ASSUMPTION]` snapshot a deterministic allocation at sale time and use a cent-balancing rule so the final refund exactly exhausts the paid/credit split; never simply multiply a discounted sale by sticker price. Confirm this with concrete mixed-payment examples before implementation.

The existing void command changes status before stock/credit side effects, has no refund step, and can be retried into a partial state. Do not expose it as the new cancellation UI until the operation is made idempotent and reconciled. Prefer a Mongo transaction for sale revision, immutable adjustment, refund/cash movement, credit reversal, pending inventory events, and outbox message. Inventory application remains asynchronous; show **stock pending** until applied. Cash refunds complete immediately only when recorded against an open processing shift. Card/transfer refunds remain pending until staff records external confirmation; the app does not execute them. Never place a future external refund call inside a DB transaction: record intent, confirm outcome, and reconcile by operation ID. `[ASSUMPTION]` Decide the settlement path for the `OTHER` payment method separately.

### Shift accounting and history

**Before:** Current report code sums only `COMPLETED` sales, and expected cash is `opening cash + cash sales + cash credit collections − cash expenses`. A later `VOIDED` or `REFUNDED` status can remove the original receipt from a regenerated report, while no cash refund debit is recorded. A report saved at shift close can disagree with live queries.

**After (proposed):** Preserve original sale receipt and report as-of original shift close. Report gross receipts, cancellation/return amounts, and net sales as separate fields. Expected drawer for a processing shift becomes `opening cash + cash received + cash credit collections − cash expenses − cash refunds paid in that shift`. If a sale in Monday's closed shift is returned for cash on Tuesday, Monday's close stays unchanged and Tuesday's drawer records the cash outflow. A historical analytics view can show the later adjustment by event date and link back to the Monday sale; never silently rewrite Monday's signed close.

Example: Monday sale of two items at 50 each brings in 100 cash. Tuesday one item is returned for 50 with a required reason and marked saleable. Monday still records the 100 receipt; Tuesday records a 50 cash payout and +1 stock unit. The sale shows one returned item, one retained item, and a 50 remaining net sale. `[ASSUMPTION]` If the original payment split cash/credit, return value is allocated against both original components so the customer is not paid cash for unpaid credit.

## Atomicity, audit, and notification contract (R3, R4, R6)

1. Mutation takes `sale_id`, store scope, expected sale revision, required reason, idempotency key, and (for returns) line IDs/quantities plus an explicit saleable toggle for each line, refund method/outcome. Recheck actor permission, original status, handoff/shift eligibility, remaining returnable quantities/value, open processing shift for cash, and store linkage on the server. Concurrent requests cannot both refund the same unit.
2. Persist append-only `sale_adjustments` with action ID, sale/store/actor, UTC timestamp, reason, line quantity/value allocation, payment/credit effect, processing shift, restock disposition, and settlement state. A unique `(store_id, action_id)` and per-line inventory event key make retries return the same result without duplicate money, stock, or notifications. The original sale has a revision/derived status for fast lists, but the history is authoritative.
3. Use one durable operation/outbox ID for stock and notification effects. Publish `sale.returned` or `sale.canceled` only after the business action commits, once per action, to active store owners under notification preferences. The owner/manager actor is stored as verified sender; the recipient is not inferred from the actor. A failed push does not undo the return/cancel.
4. Reconciliation detects committed adjustments with missing stock event, cash movement, credit reversal, or notification outbox delivery. Surface pending/failed effects in detail; never mark an externally unconfirmed refund as paid. Test interruption after each write boundary, retry, concurrent requests, and replay of the same idempotency key.

## Before versus after, in plain English

| Situation | Today | Proposed behavior |
| --- | --- | --- |
| Owner wants last week's sales of a product | Shift-by-shift API list; no store-wide UI search. | One filtered list with next-page cursor; tap a sale for its saved prices and history. |
| Owner taps a `sale.completed` notice | Inbox only follows product/variant routes. | Opens `/sales/:sale_id` after a fresh permission check; otherwise opens safe notice detail. |
| Cashier voids a paid sale | Worker cannot void; owner/manager void changes status and restocks, but no refund payout is recorded. | Owner/manager confirm a full cancellation, money reversal and stock event are linked to one audited operation. |
| Customer returns one of two items next day | No return command. A full void would reverse both and distort the old shift. | A partial return records just one line, a required reason, a saleable toggle, its refund, and a new-shift cash payout; old shift close stays intact. |

## Confirmed product decisions (2026-11-30)

1. Cancellation is full-sale only before handoff in the original open shift; anything later uses a return.
2. Partial item returns are supported in the first release, with cumulative returned quantities capped by the sale.
3. Owners/managers can view all active-store sales and perform adjustments; any active worker assigned to the store can read its sales but cannot adjust. The UI sales list defaults workers to their current/open shift; an authorized notification can open same-store sale detail after fresh server authorization.
4. Every return needs a reason and an explicit saleable toggle before stock is restored.
5. Cash refunds complete immediately; card/transfer refunds remain pending until external confirmation is recorded.

## Remaining design assumptions

- `[ASSUMPTION]` A recorded handoff flag or equivalent evidence will be available to distinguish cancellation eligibility from returns. The UI and backend must use the same authoritative fact; no client-only checkbox may grant cancellation.
- `[ASSUMPTION]` Partial-return value uses a deterministic cent-level allocation of original discount, tax, and paid/credit portions. Confirm examples before an adjustment story becomes APPROVED.
- `[ASSUMPTION]` `OTHER` payment refunds remain unavailable until a settlement policy is selected. Card/transfer confirmation requires a reference and actor/time audit; exact evidence format is a later design decision.
- `[ASSUMPTION]` Historical product IDs are backfilled only when a trustworthy catalog mapping exists; list defaults and limits remain implementation proposals above.

## Boundaries

- This is architecture and backlog planning only: no source edits, real refunds, inventory writes, or notifications sent. `SALES-01` is the approved first build story; later search/detail/adjustment work is unsliced and remains DRAFT until its remaining assumptions are resolved.
- Keep tax/fiscal document rules, card/bank refund execution, exchanges, chargebacks, and customer self-service out of this initiative until separately specified. Existing invoice behavior is described as code behavior, not a legal conclusion.
- The UI must not imply that a status change itself moved money or stock. A partial or failed action stays visibly pending with an audit trail and a retry path.

## Done when

- The approved first story protects the three existing sale read routes by active store membership, including for workers. The product owner later slices search/detail/adjustment work into stories with explicit dependencies; the future sales UI defaults worker lists to the current/open shift and resolves the remaining design assumptions before related stories are approved.
- Store-scoped search proves all five filters, mixed filters, stable cursor pages, historical product-name fallback, and representative indexed query plans.
- Detail and receipt deny unauthorized cross-store or revoked users; notification taps reach sale detail for eligible owner/manager recipients and safe fallback otherwise.
- Cancellation and return tests prove item-level stock routing, exact refundable limits, payment/credit reconciliation, cash drawer placement, immutable closed reports, audit history, idempotency, concurrency, and recovery from interrupted side effects.

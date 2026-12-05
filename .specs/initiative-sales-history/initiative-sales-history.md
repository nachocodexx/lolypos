# Sales history, detail, returns, and cancellations

Status: APPROVED product rules, 2026-11-30. The read-authorization foundation story SALES-01 is DONE. Sources include the request to inspect existing sale, inventory, shift, and UI code, five confirmed product decisions on cancellation, partial returns, roles, restock, and refund timing, the notification catalog in [NOTIF-05](../initiative-notifications-platform/epic-notification-expansion/tickets.toml), and the [architecture spine](arch-spine.md). Remaining tagged design details stay DRAFT.

## Requirements

- **R1** (user request): List a store's historical sales with backend filters for client, product, date, status, and cashier/worker, plus bounded pagination and mobile-friendly search controls.
- **R2** (user request): Show an authorized, stable sale detail with original item prices, payment, customer, cashier, shift, receipt/folio, status, and adjustment history. The route also serves as the destination for `sale.completed`, `sale.returned`, and `sale.canceled` notifications, with in-app notice detail fallback.
- **R3** (user confirmation 2026-11-30): Cancellation is full-sale only before handoff in the original open shift. After handoff or shift close, use a return, including partial item quantities in the first release. Record stock disposition, money movement, sale state, required reason, actor, and time without erasing the original sale.
- **R4** (user request): Reconcile cancellation and return effects with open/closed shift cash, credit balances, reports, and inventory so repeated or failed requests cannot count twice.
- **R5** (user confirmation 2026-11-30; read scope reconciled 2026-12-02): Owners and managers can view all sales in their active store and process returns/cancellations. Any active worker assigned to a store may read sales in that store but cannot process either adjustment. The worker sales list defaults to their current/open shift; direct navigation from an authorized notification to any sale in the same store is permitted after fresh server authorization. Cross-store and revoked-access behavior is enforced by the server.
- **R6** (notification catalog decision): Publish owner-scoped `sale.returned` and `sale.canceled` notices only after their durable business action commits; preserve the broader owner/manager audience of the separate `sale.completed` notice until a product decision changes it.

## Constraints

- **C1** (existing sale model): Preserve original sale item price, quantity, payment, invoice/folio, and original shift identity. Add compensating records and derived status; do not delete or silently rewrite a historical payment.
- **C2** (existing authorization, clarified by R5/POS-09): Every list, detail, receipt, and mutation path must authorize the sale's store and the caller's permitted scope on the server. Store reads require active membership for all roles; workers cannot perform adjustments. UI defaults do not limit server-authorized detail access. A client-provided `store_id` or route ID is never sufficient authority.
- **C3** (existing inventory model, user confirmation): Use the sale item's stored `inventory_scope`, `inventory_scope_id`, and `units_per_pack`; a return requires a reason and explicit saleable toggle for each returned line. Only confirmed saleable returned units become positive inventory events. Reference each adjustment/line uniquely, and preserve the asynchronous inventory processor's retry safety.
- **C4** (existing shift reports): Separate original sale cash receipts from later cash refunds. A closed shift report keeps its as-of-close numbers; a later refund belongs to the processing shift and historical corrections remain visible, not silently recomputed into the old report.
- **C5** (existing payment methods, user confirmation): A cash refund completes immediately when recorded against an open processing shift. Card and transfer refunds remain pending until external confirmation is recorded; changing the sale status cannot imply that money moved. The app has no card or transfer refund processor. The `OTHER` method needs a separate settlement rule before its adjustment flow is approved.
- **C6** (notification platform): A notification is recipient-scoped and links only to an authorized detail route; sender, event ID, and recipients are verified server-side. Retried actions do not create duplicate notices.
- **C7** (query reliability): Use a stable `(created_at_utc, sale_id)` ordering and a store-bound cursor. Filters and cursor must be validated; no unbounded scan or cross-store result.

## Boundaries

- This document creates no application code and no automatic notification producer. The two sale adjustment types remain DRAFT in the notification catalog until their business actions exist.
- No payment gateway integration, card-network refund, bank transfer, exchange, customer self-service, tax/fiscal advice, or historical data deletion is approved here.
- Cancellation is full-sale only in the original open shift before handoff. A return handles any sale after handoff or after the original shift closes, and may return selected line quantities in the first release.
- Owners/managers may view all sales in their active store and execute return/cancel; any active worker assigned to the store may read its sales but may not execute adjustments. The worker list defaults to current/open-shift sales, and authorized notification links can open same-store sale detail.
- Every return requires a reason and an explicit saleable toggle before any returned quantity enters inventory. Cash refund completion and card/transfer pending settlement follow C5.
- `[ASSUMPTION]` The way staff records the physical handoff and the cent-level allocation of discounts, tax, and mixed credit payments still need concrete design. The `OTHER` payment method's refund settlement rule is also open.

## Done when

- An approved sequence of epics/stories implements R1–R6 under C1–C7, with concrete UI/API verification for filtered pagination, authorization, sale detail, action history, stock routing, cash/credit accounting, closed-shift reports, and notification links. Only the read-authorization foundation is approved now; later work still requires story slicing.
- Tests cover two stores, roles, deleted catalog targets, tied timestamps, concurrent adjustment attempts, retries after partial failure, repeated returns, canceled/returned status combinations, cash versus external payment, and report recalculation without silent historical changes.
- `SALES-01` first verifies the existing sale, receipt, and shift-sale read routes against R5/C2 before a history/detail UI uses them. The remaining `[ASSUMPTION]` details in Boundaries are resolved before dependent adjustment stories become APPROVED. The user marks completed stories DONE after verification; SALES-01 is DONE.

## Epics and stories

Statuses and HITL flags follow the master backlog and the matching epic boards.

### Authorized sale reads

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| SALES-01 | Guard existing sale, receipt, and shift-sale read routes | Checks active store membership on sale detail, receipt, and shift-sale read routes. Any assigned store worker may read that store's sales. | DONE | No |

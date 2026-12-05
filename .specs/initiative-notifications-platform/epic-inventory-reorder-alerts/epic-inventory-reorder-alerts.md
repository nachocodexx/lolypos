# Inventory reorder alerts

Status: BUILT, with backend and device verification open. After: `epic-core-notifications`. Source: [inventory reorder notifications proposal](../../inventory-reorder-notifications.md).

## Requirements
- **R1** (initiative R3): One alert episode per store and inventory scope opens/resolves on stock and threshold changes, including shared and variant inventory.
- **R2** (initiative R3): Durable, idempotent delivery and reconciliation avoid duplicate notices after retries or initial rollout.
- **R3** (initiative R4): Owner/manager inbox and optional device push link to authorized inventory destinations without replacing in-app records.
- **R4** (initiative R5 and INV-05 decision): Verify sale/adjustment, restock, threshold edits, disabled `0`/`null` thresholds, positive enabled thresholds, retries, two stores/recipients, and delayed delivery. UI and backend must require `reorder_point >= 1` for enabled product/variant alerts; `0` or `null` means disabled and produces neither low-stock nor out-of-stock notices.
- **R5** (initiative R11, user decision 2026-11-30): A zero-stock transition creates a distinct critical notice and one zero-stage push attempt inside the same active alert episode. No further zero push occurs until stock rises above the reorder point and a later episode opens.
## Constraints
- **C1** (initiative C3): Keep one active episode per scope; at most one low-stage and one zero-stage delivery per recipient in that episode. Remaining at zero or rising only to/below the reorder point cannot send another zero push. Only stock above the reorder point resolves the episode; a later episode may notify again.
- **C2** (INV-05 user decision, 2026-11-30): `reorder_point = 0` or `null` disables both low-stock and out-of-stock notices. Enabled alerts require `reorder_point >= 1` on products and variants, enforced by UI validation and backend rules. Low-stock is `1 <= stock <= reorder_point`; out-of-stock is `stock == 0`. No database migration is needed during development. Worker eligibility is tracked in NOTIF-14 and the separate zero-stage escalation in INV-06.
- **C3** (initiative C10): Zero-stage push uses a distinct non-sensitive tag/identifier and remains idempotent across reconciliation and retries; device push is still opt-in.
## Boundaries
- Worker stock delivery is tracked in NOTIF-14. No new always-on transport in this epic.
## Done when
- Core epic is accepted, backend integration and device cases pass, and user marks stories DONE.
- INV-03 verifies the INV-05 threshold policy in UI and backend, including enabled product/variant values, disabled `0`/`null` values, and no low/zero notices for disabled alerts.
- The separate zero-stock notice and second push attempt pass direct-to-zero, low-to-zero, retry, two-store, and subscribed-device checks before INV-06 is marked DONE.

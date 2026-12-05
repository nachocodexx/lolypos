# Authorized sale reads

Status: DONE; `SALES-01` completed with user sign-off. Source: [initiative R2/R5 and C2](../initiative-sales-history.md), [architecture spine](../arch-spine.md), and user confirmation that active store members can read store sales. Reconciled 2026-12-02: backend access follows POS-09 for workers as well; UI list defaults may remain current/open-shift only.

## Requirements

- **R1** (initiative R5/POS-09): Authorize existing sale detail and receipt reads by the sale's actual store. Any active OWNER, MANAGER, or WORKER member of that store can read every sale there, including sales from another worker or a closed shift.
- **R2** (initiative R5/POS-09): Authorize existing shift-sale list reads by the shift's actual store. Any active member of that store can read its shift sales. The separate future UI list defaults workers to their current/open shift; this is not a backend authorization restriction.
- **R3** (initiative R2): Preserve successful response shapes and route paths so checkout receipt and future notification links can use the hardened reads.

## Constraints

- **C1** (initiative C2): Authorization uses server-loaded sale/shift ownership, current store membership/role, authenticated profile ID, and shift status. Never trust a caller-supplied store ID, worker ID, or notification payload to grant access.
- **C2** (initiative C1): Do not mutate sale, shift, payment, invoice, or inventory records during a read. An unauthorized request returns no sale/receipt/list body.
- **C3** (existing route contract): Keep `GET /sales/{sale_id}`, `GET /sales/{sale_id}/receipt`, and `GET /sales/shift/{shift_id}` compatible for authorized callers. A missing resource remains a not-found response; denied access follows the existing guard's forbidden response.

## Boundaries

- This epic fixes the three existing read routes only. New store-wide search, sale-history UI, return/cancel mutations, payment settlement, and notification production are separate future stories.
- Backend reads are available to any active member of the sale's store, regardless of which worker opened the shift or whether the shift is closed. Owner/manager and worker access remains limited to stores where they currently hold active membership. The UI list default can remain narrower.
- Existing `POST /sales/{sale_id}/void` permissions and behavior are unchanged by this read-authorization story; the later cancellation story will reconcile its business effects.

## Done when

- For all three routes, any active owner, manager, or worker membership in the sale/shift store permits the same payload as before. Cross-store users, revoked users, inactive-store managers/workers, and requests to a missing ID cannot disclose sale data. A direct same-store sale URL opened from an authorized notification succeeds after fresh authorization.
- HTTP integration tests exercise each role and route, including workers reading another worker's and closed-shift sales, cross-store/revoked/inactive access, and direct notification-derived IDs. Store and shift ownership is loaded server-side. Existing authorized checkout receipt and void behavior still pass relevant tests.
- Developer documents the changed guard flow and test evidence; the user has marked `SALES-01` DONE after review.

# SALES-01 — Guard existing sale, receipt, and shift-sale read routes

Status: DONE (user sign-off). Manual check (HITL): No.

## Build plan

- Verify the existing [HARDEN-04 implementation](../../initiative-domain-hardening/epic-domain-hardening/story-harden-04-plan.md) against [SALES-01 R1–R3 and C1–C3](epic-sales-read-access.md). The shared guard already loads current membership and store status for the store on the saved sale or shift. The receipt uses the authorized sale, and the shift list filters by both the shift and its store. Reuse these application paths and their existing response contracts.
- Extend `lolypos/tests/test_sale_read_authorization.py` to exercise a direct sale URL derived from an authorized notice and verify a fresh membership decision when that URL is reopened. Reuse existing HTTP coverage for owner, manager, and worker, closed shifts, cross-store and revoked access, inactive stores, missing IDs, and response compatibility.
- Run the sale-read authorization file, the checkout receipt cases in `lolypos/tests/test_payment.py`, and the void cases in `lolypos/tests/test_sales.py`. Run Ruff on the changed Python file.
- Record results here, mark the story BUILT in the two ticket boards and initiative table, and refresh the next-story prompt.

## Interface

The existing detail, receipt, and shift-sales routes use their current response schemas. The completed-sale notice stores its sale ID internally and the inbox opens notice detail. The regression uses that stored ID to exercise the planned direct sale URL. The sale detail endpoint makes its own authorization decision from the authenticated user and saved sale record each time it is requested.

## Walkthrough

- The shared sale dependency loads the sale and authorizes `store:read` using its persisted store. The receipt assembles its response from that authorized sale. The shift list loads the shift, authorizes its persisted store, and queries by both shift and store IDs.
- The authorization service resolves the signed-in profile and checks current store assignment, role, and store status. Active owners, managers, and workers can read same-store sales from open or closed shifts. Only a current owner member can read an inactive store. Missing sales and shifts return 404. Store authorization failures return a generic 403.
- The added test in `lolypos/tests/test_sale_read_authorization.py` completes a worker checkout, opens the resulting notice as an authorized manager, and uses the sale ID recorded on the notice to fetch the original sale. It uses the same URL and manager after revoking membership and checks for a 403 without sale data.

## Verification

Run from `lolypos/` with `LOLYPOS_MONGODB_URI` pointing to a disposable local MongoDB replica set.

- `poetry run pytest tests/test_sale_read_authorization.py -q --tb=short -o addopts=''` passed all 13 tests.
- `poetry run pytest tests/test_payment.py tests/test_sales.py -k 'receipt or void' -q --tb=short -o addopts=''` passed all 8 selected tests. The selection deselected 12 unrelated tests.
- `ruff check tests/test_sale_read_authorization.py` passed.

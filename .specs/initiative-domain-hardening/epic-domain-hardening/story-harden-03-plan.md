# HARDEN-03 — Bind sale creation to caller and store shift

Status: DONE by user authorization on 2026-12-03. Product-owner review completed 2026-12-02 against confirmed POS-07, initiative R3/C1-C3, and the HARDEN-03 ticket. This story has no `after` prerequisite. Existing build and verification evidence is retained below.

## Requirements

- **R1** (POS-07; initiative R3): A sale is valid only when its loaded open shift belongs to the requested `store_id` and to the authenticated caller (`shift.user_profile_id == caller`).
- **R2** (POS-07; initiative R3): Reject a closed shift, another user's shift, or a shift from another store before writing a sale, payment, or inventory event.
- **R3** (POS-07; initiative R3): Preserve checkout for a valid open shift belonging to the caller in the requested store.

## Constraints

- **C1** (initiative C1): Take caller identity from authenticated server context and shift/store values from authoritative loaded records; client-supplied IDs do not establish permission.
- **C2** (initiative C2): Perform both ownership and store-binding checks before any durable sale, payment, or inventory write.
- **C3** (initiative C3): Keep authorized checkout route and response contracts compatible; rejected attempts disclose no protected data.

## Boundaries

- No changes to application source as part of this approval artifact.
- No sale-read authorization changes (HARDEN-04), store lifecycle policy (HARDEN-02), UI behavior, or new checkout features.

## Done when

- Unit/domain and focused HTTP tests show valid same-caller, same-store open-shift checkout succeeds.
- Tests show a closed shift, another caller's shift, and a same-caller shift from another store are rejected.
- Tests prove each rejected attempt leaves sale, payment, and inventory state unchanged.
- Existing authorized checkout tests and response contracts continue to pass.

## Implementation plan

- Update `lolypos/src/lolypos/contexts/sale/application/use_cases.py` to compare the loaded shift's store and user profile with `CreateSaleCommand.store_id` and `CreateSaleCommand.worker_profile_id` immediately after loading the shift. Validate both bindings before checking its status and before any checkout side effects, including promotion usage, sale and payment persistence, inventory events, and customer credit. The route already sets `worker_profile_id` from the authenticated user and publishes the sale completion notice only after the use case returns a sale.
- Update `lolypos/src/lolypos/contexts/sale/api/router.py` to keep the requested store's HTTP status guard and let the use case load and validate the shift once. Keep the use-case signature, checkout request, and success response. [ASSUMPTION] Use the existing business-rule response format (HTTP 422) for either binding mismatch, with the same generic message and no shift owner or store details. Keep the existing missing-shift and own closed-shift responses.
- Add `lolypos/tests/test_checkout_shift_binding.py` to exercise the use case and HTTP checkout. Cover another caller's shift, the caller's shift in a different active store, the caller's closed shift, and the caller's open shift in the requested store. Check that rejected requests cause no sale, payment, inventory, promotion, customer credit, or completion notice writes. Align existing valid sale use-case fixtures in `lolypos/tests/use_cases/test_sale_use_cases.py` with their shift owner. Run only the new targeted pytest file and file-scoped Ruff as requested.

## Implementation walkthrough

- `contexts/sale/api/router.py` checks the requested store's status and passes the authenticated profile ID to checkout. The use case performs the shift lookup. Sale completion notices run after successful checkout.
- `contexts/sale/application/use_cases.py` compares the persisted shift's store and owner with the requested store and authenticated caller, then checks that the shift is open. These checks run before customer and inventory processing or any durable write. Either binding mismatch returns a generic HTTP 422 without revealing shift details. A matching closed shift returns the existing validation error.
- `tests/test_checkout_shift_binding.py` exercises valid checkout and rejection for closed, other-caller, and other-store shifts at the use-case and HTTP layers. The HTTP tests compare MongoDB state before and after denial. The closed foreign shift case verifies that the response does not reveal its status.
- `tests/use_cases/test_sale_use_cases.py` aligns existing checkout fixtures with their shift owner and removes unused imports flagged by the scoped lint check.

## Verification

- `poetry run pytest tests/test_checkout_shift_binding.py -q --tb=short -o addopts=''` passed all 9 tests, including HTTP tests against a disposable MongoDB replica set. None skipped.
- Ruff passed on the sale router, sale use case, checkout shift-binding test file, and existing sale use-case test file. Pytest ran only the checkout shift-binding file under the requested verification scope.

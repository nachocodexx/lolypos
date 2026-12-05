# Architecture revision: full catalog and mixed-stock shift demo

Status: DEMO-02 BUILT on 2026-11-28, pending disposable Compose and phone verification. The built DEMO-01 command remains a narrow one-variant fixture. This revision supersedes the two-store setup in [arch-spine.md](arch-spine.md); implementation and test results are in [the DEMO-02 build plan](epic-shift-demo-fixture/story-demo-02-plan.md). See [initiative](initiative-demo-data.md) and [UX-22](../initiative-mobile-ux/epic-checkout-operations/ux-22-mobile-review.md).

## Behavior before DEMO-02 and cause of the error

Before DEMO-02, `lolypos/scripts/seed_demo_shift.py` required `--store-id`, `--worker-id`, and `--variant-id`. `worker_id` is the local user profile ID of a cashier associated with the store and shift. `variant_id` is the ID of one sellable product option/SKU. `FixturePlan` holds only that variant, and `make_documents` adds it to every sale. The script validates an existing active worker and active per-variant product with sufficient stock; it creates no brand, category, product, variant, or worker. That is the direct cause of the error and the single-product output.

The catalog API can list and create brands, categories, products, and variants. Products have `per_variant` or `shared` inventory type. Shared sales consume `quantity × units_per_pack` from a product pool; per-variant sales consume sold quantity from a variant stock item. The inventory API replenishes and processes stock events. `seed_products.py` clears catalog collections, so it is unsuitable.

`OpenShiftUseCase` checks a worker's open shift and another shift on the same schedule entry **today**. A synthetic closed shift dated yesterday can coexist with an API-open shift today in the **same demo store**, subject to today's schedule and role checks. The old second-store design adds unnecessary switching for the user's UI review. The historical shift still bypasses normal opening and checkout rules.

## Traceability

- **R1–R9:** Preserve reproducible local setup, Xolo-backed staff, current and past shifts, report verification, linked records, optional paced mode, and explicit store ownership in [initiative-demo-data.md](initiative-demo-data.md).
- **R10:** `--products N` selects up to N eligible existing products in the chosen store and creates only the shortage, with seed-generated varied products/variants and enough brands/categories.
- **R11:** Include and sell both `per_variant` and `shared` products, with correct stock scope and shared pack sizes.
- **R12:** Spread varied completed sales around a requested hourly average, or honor an exact count, with seeded random times, baskets, and payments.
- **R13:** Accept `--worker-id` as an authoritative existing-worker choice; otherwise discover or provision an eligible worker. Never substitute another worker for an invalid explicit ID.
- **R14:** Default to uniform product popularity; offer calibrated exponential popularity where a requested top X% of products receives at least Y% of primary-product sale selections.
- **R15:** Offer `--cover-all-variants` to guarantee at least one sale per selected variant when the count and concentration allow it.
- **R16:** Assign the resolved worker ID to the historical shift and all its sales, and to a current open shift when one can be opened or reused for that worker.
- **C1–C8:** Retain local-only direct fixture writes, API setup, strict store checks, no collection wipes, transaction, report verification, and secret-free manifest.
- **C9:** Select existing catalog deterministically within one dedicated demo store; never choose the first global record, rename or delete records, or change an existing price.
- **C10:** Plan consumption by variant or product pool before writing, process API replenishment events first, and reconcile balances and synthetic sale events afterward.
- **C11:** `--worker-id` is optional but authoritative when supplied; validate active same-store worker profile, membership, and shift-open permission before writes. No `--variant-id` is required.
- **C12:** Every selected product appears in at least one sale; with variant coverage enabled, every selected variant does too. Reject infeasible sale-count/concentration combinations before writes and show the minimum sale count needed.
- **C13:** The live shift API assigns its authenticated caller as worker. Authenticate as the selected worker and verify the session profile ID, or reuse an existing matching open shift; never open under the owner and label it as the selected worker's.

## Implementation contract for DEMO-02

Extend `seed_demo_shift.py` with a UX-22 setup scenario. This requires a multi-variant sales planner in the existing fixture engine; simply calling unchanged DEMO-01 cannot meet the requirement. Preserve its narrow CLI for existing users. Use API calls for store, staff, catalog, replenishment, inventory processing, and current shift. Use the guarded local MongoDB transaction for the past closed shift, timestamped sales, processed inventory sale events, stock balances, and snapshot. Invoke the existing report generator after commit and verify via the report API. Do not change server or browser clocks.

The UX-22 scenario now accepts this command from `lolypos/`:

```sh
poetry run python scripts/seed_demo_shift.py \
  --scenario ux22 --mode fast-history --run-id ux22-catalog-01 \
  --store-id "$DEMO_STORE_ID" --worker-id "$DEMO_WORKER_ID" \
  --shift-date 2026-11-27 --start-local 09:00 --duration-hours 8 \
  --brands 3 --categories 4 --products 20 --variants-per-product 2 \
  --stock-mix per_variant:50,shared:50 \
  --sales 100 --product-distribution uniform --cover-all-variants --seed 42 \
  --payment-mix CASH,CARD,TRANSFER,OTHER \
  --output /tmp/ux22-catalog-01.json --dry-run
```

For a concentrated best-seller example, replace the uniform flags with `--sales 200 --product-distribution exponential --top-products-percent 20 --top-sales-percent 80 --cover-all-variants`. With 20 products and two variants each, four popular products receive at least 160 sales; the other 16 share at most 40, enough to sell each of their 32 variants and still leave eight variable tail selections. The minimum feasible count is 160. Without `--cover-all-variants`, `--sales 100` is sufficient to sell every product at least once, but some variants may remain unsold. `lolypos/seed_store.sh` contains existing-store and fresh-store Compose examples.

For normal execution, first run a command with `--dry-run` to inspect the selected worker, chosen products, and counts, then run the same command without `--dry-run`. `DEMO_WORKER_ID` is the existing worker's **local user profile UUID**, not an Xolo username or shift ID. Set owner/Xolo credentials and local MongoDB settings as documented by that implementation. `--worker-id` is optional when `--store-id` is given; if omitted, discover/provision a worker. Omit both IDs to create a new demo store and worker. Reject `--worker-id` without `--store-id`, because the selected worker's store membership cannot be assumed for a newly created store. `--shift-date` must be a past date in that store's timezone. Both examples use the new `--scenario ux22` path; the original single-variant path remains available without it.

Omit `--store-id` to create one run-labeled demo store through the API. The selected or created store owns the catalog, both shifts, every sale, inventory record, and report. Owner credentials, worker provisioning credentials, and local MongoDB settings come from environment or an ignored local secret file. The manifest records one `store_id`, the resolved `worker_id`, the historical and live shift IDs with their assigned worker IDs, catalog IDs, reused/created counts, actual sale count, stock reconciliation, report ID, and UI routes, without credentials. [ASSUMPTION] The new flags and default counts above are finalized in DEMO-02; `--sales N` overrides the average with an exact count.

| Step | Contract |
| --- | --- |
| Store and worker | Authenticate owner. Validate an explicit local owner-accessible demo store in both API and MongoDB, or create one. If `--worker-id` is supplied, verify it is an active local user profile with active worker membership and shift-open permission in that exact store; reject wrong-store, missing, inactive, or unauthorized IDs before writes. Otherwise find a deterministic eligible worker or provision a run-labeled one through `POST /stores/{id}/staff`. [ASSUMPTION] Dedicated demo stores use `[UX-DEMO:]` names. |
| Catalog | List brands, categories, active products, and active variants in the selected dedicated demo store. Sort by normalized name/SKU and ID; select up to N existing products that satisfy the requested inventory-type quotas. Create only the missing slots by type through the API, including seed-generated varied names, variants, unique SKUs, price/cost, and brand/category assignment. Fill missing variants on selected products. Record reused/created IDs. Do not rename, delete, or change existing prices. A new run ID with an unchanged completed catalog creates no duplicate products. |
| Stock | Ensure the requested type mix; create missing types if existing catalog cannot satisfy it. Use at least two pack sizes, e.g. 1 and 6, for shared variants. Replenish deficits through API, process events, and read balances. |
| Sales plan | Resolve store timezone and a past eight-hour window. Default to approximately uniform time coverage: random minutes within each hour and seeded hourly variation around `--avg-sales-per-hour`; `--sales N` fixes the total. Independently select a primary product using uniform or exponential popularity, then a variant, quantity, and payment. Every selected product must occur in at least one sale. With 8+ sales, place at least one sale in each hour. Reserve all stock by scope, including shared `quantity × units_per_pack`, before writing. Use valid price/cost/tax snapshots. [ASSUMPTION] Start with one product line per sale so sale-count concentration matches product reports; exclude promotions, credit, refunds, and voids. |
| Historical commit | Reject run/date collisions, cross-store references, insufficient stock, and pending stock events. In a local replica-set transaction insert the closed shift with `user_profile_id` and `closed_by_user_profile_id` equal to the resolved worker ID, sales with `worker_profile_id` equal to that ID, embedded items/payments/invoices, matching processed events, ending balances, and snapshot. Use app domain constructors and document serializers. Set synthetic timestamps on embedded records too; leave no event pending for double deduction. |
| Report and live shift | Generate report after commit; read it through `GET /stores/{store_id}/shifts/{shift_id}/report` and compare duration, hourly counts, sale/payment totals, inventory, store ownership, and worker attribution. Reuse a current open shift only if its `user_profile_id` equals the resolved worker ID. To create one, authenticate as that worker, verify the session profile ID equals `--worker-id` or the auto-resolved ID, then call today's schedule/shift APIs. `POST /shifts/open` always assigns the authenticated caller. If credentials or schedule access are unavailable, report the closed history as ready and the live shift as unavailable. Never alter an unrelated schedule or open under an owner's session and mislabel it. |

Dry run validates the local target and prints the plan without writes. Re-read catalog and stock before commit because they may change after preview. A task-local random generator with a fixed seed reproduces a plan for the **same catalog snapshot and runtime version**; record the seed and chosen catalog IDs in the manifest. A run ID is single-use; a new run ID can reuse catalog, but the same historical date/window must not be duplicated. Report-generation failure after commit leaves a secret-free recovery manifest. Generate new names from category-compatible word templates and seeded variant attributes; check names/SKUs for collisions in the selected store and retry deterministically or fail if the template space is exhausted.

### Product selection and feasibility

`--product-distribution uniform` is the default. Reserve one sale for each selected product, then use equal weights for the remaining primary-product selections. Uniform means approximately equal product counts after finite seeded sampling, not identical counts. The time schedule remains approximately uniform across the eight-hour window.

`--product-distribution exponential` ranks the N selected products in a **seeded random order**, then gives rank `r` weight `exp(-lambda × r)`. Choose positive `lambda` so the first `k = ceil(N × X / 100)` products have an expected Y% of selections. Allocate exactly `ceil(S × Y / 100)` of the S sale slots to this top group and the remainder to the other products. Within each group, reserve one slot per product (or per variant when coverage is requested), then sample remaining slots with rank weights. Shuffle all slots across the uniform time schedule so best sellers do not all appear at one time of day. Rounding makes the realized top-group share at least Y%, even in a small demo sample. This is an **exponential falloff by product rank**, not exponentially distributed time between purchases. [Python's weighted random choices](https://docs.python.org/3/library/random.html) support this without a new dependency; [NumPy's exponential sampler](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.exponential.html) samples continuous values and is not itself the product-ranking rule.

Validate `0 < X < 100`, `50 < Y < 100`, `Y > X`, and `k < N`. With S planned sales, require `S >= N`, `ceil(S × Y / 100) >= k`, and `S - ceil(S × Y / 100) >= N - k`; compute the smallest integer S meeting all three. For N=20, X=20, Y=80, k=4. The other 16 products need at least 16 of the remaining 20% sale slots, so S must be at least 80; `--sales 64` must fail with a message such as “use at least 80 sales or lower the concentration.” `--cover-all-variants` applies the same checks to the number of selected variants inside and outside the top-product group. With two variants per product, the 32 tail variants require at least 32 tail slots, so S must be at least 160. The manifest lists product ranking, target and realized selection counts/shares, every variant's count, and actual revenue share separately. Revenue share may differ because prices vary.

For the example, a fresh store gets at least 3 brands, 4 categories, 20 products, and 40 variants, with 10 products of each inventory type. With eight eligible products that fit the stock-type quotas, the run reuses eight and creates 12. With 20 eligible products across both required types, it creates none; with 20 per-variant products and no shared products, it selects ten per-variant products and creates ten shared products. `--sales 100` makes 100 sales across 09:00–17:00. In exponential 20/80 mode, four seeded products receive at least 80 primary-product sales and the other 16 share at most 20, with every product represented. The report duration is exactly 28,800 seconds when the window has no daylight-saving offset change. Multiple SKUs and payments make catalog, inventory, charts, and report screens useful immediately.

## External reference comparison

The latency and maintenance judgments below are architectural inferences from the linked documentation and repository code, not measured benchmarks.

| Approach | Latency | Fault tolerance | Complexity and operations |
| --- | --- | --- | --- |
| **LolyPos API setup + local MongoDB transaction (recommended)** | API setup and one worker authentication take normal request time; eight-hour history writes without eight hours of waiting. | Transaction commits linked history together; explicit worker-ID checks prevent misattribution; report generation after commit needs recovery. | Preserves app catalog/identity rules and live shift caller identity, but requires a precise synthetic sale and stock planner. [MongoDB transactions](https://www.mongodb.com/docs/manual/data-modeling/enforce-consistency/transactions/). |
| **[Laravel seeders/factories](https://laravel.com/framework/docs/12.x/seeding)** | Programmatic varied data generation and assigning a worker foreign key are quick. | Multi-record consistency and authentication of that worker still need explicit design. | Good model for parameterized counts and ordered creation; no existing LolyPos equivalent covers Xolo and stock. |
| **[Django serialized fixtures](https://docs.djangoproject.com/en/5.2/topics/db/fixtures/)** | Prebuilt data with a worker reference loads quickly. | Fixture loading saves raw data without normal model save behavior, so identity and app effects need independent checks. | Good for a fixed snapshot, cumbersome for chosen worker/store IDs, catalog reuse, and randomized counts. |
| **[Python standard-library weighted choices](https://docs.python.org/3/library/random.html)** | N-product weights and S selections are small in this demo, so sampling adds little work compared with API setup. | Deterministic seed and a pre-write feasibility check make the selection plan inspectable; transaction still handles persistence. | Handles uniform and calibrated rank weights without an extra dependency; finite samples need an explicit quota to guarantee the requested top share. |
| **[Stripe sandbox test clocks](https://docs.stripe.com/billing/testing)** | Fast time progression inside a sandbox. | A LolyPos version would require one injected clock across shifts, sales, reports, and background jobs. | Better future end-to-end simulation, but needs backend/deployment changes. |
| **[Playwright browser clock](https://playwright.dev/docs/clock)** | Advances client timers quickly. | Server timestamps stay real, so historical reports do not change. | Useful for UI timer tests, insufficient for this dataset. |

MongoDB transactions require a replica set or sharded cluster; the local Compose stack configures a LolyPos replica set. This hybrid design also honors the user's preference to inject historical documents/events rather than wait through a real shift or issue timed checkout calls.

## Boundaries

- This architecture document originally changed specifications only; the later DEMO-02 build is recorded in its build plan.
- Direct history tests UI/report read models, not live checkout authorization, stock checks, background processing, or a real eight-hour open shift.
- No remote/production writes, collection wipe, clock change, or automatic cleanup.
- Customers, expenses, promotions, credit, and other full-UI records require later stories. Human phone review remains HITL.

## Done when

- One documented command accepts an explicit `--worker-id` with `--store-id`, selects or creates one local demo store, reaches requested catalog counts, and reports reused/created IDs. Omitting the worker ID still discovers or provisions a worker; no variant ID is needed.
- With N requested products, reuses existing products up to each stock-type quota and creates only each type's deficit, generating varied names/SKUs/variants from the seed without duplicates; a new run ID on an unchanged complete catalog creates zero more products.
- Both stock types and two shared pack sizes exist and appear in historical sales. Events and ending balances reconcile by variant or product pool; no synthetic sale event remains pending.
- Seeded random sales span all eight hours, include multiple products/variants and payment methods, honor exact count or report actual average-derived count, and stay within planned stock.
- Uniform is the default product distribution and samples products approximately evenly; exponential X/Y mode records the seeded top group and gives it at least Y% of completed primary-product sale selections while every selected product receives at least one sale. Infeasible input fails before any write with a computed minimum sale count. Sale times remain uniformly spread by default in both modes.
- When `--cover-all-variants` is selected, every chosen variant receives at least one sale and the dry run validates the larger minimum count before any write.
- The API returns the closed report with 28,800-second example duration, matching sale/hour/payment totals and store ID; no sale lies outside the window.
- With an explicit `--worker-id`, the closed shift, all its sales, and manifest contain exactly that ID. A matching current shift is reused or opened through that worker's session; a mismatched session or wrong-store/inactive worker ID cannot create a shift for another person.
- A current API-open shift is visible in the same store when schedule rules permit, or the CLI gives a precise partial-success reason. The owner reviews catalog and report on a phone.
- Dry run makes no writes. Invalid store/database, cross-store identity, duplicate run/window, ineligible catalog, or insufficient stock fails clearly. Post-commit report failure leaves a recoverable secret-free manifest.

## Open questions

1. [ASSUMPTION] The selected store is dedicated to demo work, so all eligible existing records in it are reusable by default. If mixed-purpose demo stores are supported later, add an allowlist.
2. [ASSUMPTION] The example counts, stock mix, and hourly target are defaults; a smaller UX-22 phone dataset may be preferable.
3. [ASSUMPTION] Keep API-paced checkout as a later mode for business-rule testing; this fixture is for report and UI inspection.
4. [ASSUMPTION] “Majority of sales” means primary-product sale count, rather than revenue. If revenue concentration is required, define a separate price-aware target and check.

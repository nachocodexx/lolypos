# Aggregates

This page explains the main aggregates in the current architecture and how they coordinate with each other.

## How to read aggregates in this codebase

In LolyPos, an aggregate is best understood as:

- a domain boundary with clear invariants,
- a root object that other parts of the system reference,
- one or more related entities or records coordinated through services.

The implementation is pragmatic: some aggregates are stored across multiple collections, but their conceptual boundaries are still visible.

## Identity aggregate

### Aggregate root

- `UserProfile`

### Responsibilities

- represent the local user record,
- link local state to Xolo's external user identity,
- store structured local settings.

### Important invariants

- one local profile per `external_user_id`,
- profile is created on first successful authenticated access if missing.

### Related concepts

- external identity in Xolo,
- nested local settings sections for general, appearance, exportation, and exploration.

This aggregate is intentionally small because authentication is out of scope for LolyPos.

## Store aggregate

### Aggregate root

- `Store`

### Internal entities

- `StoreUser`

### Responsibilities

- represent a POS store,
- assign local users to the store,
- express store-scoped roles.

### Important invariants

- store creator becomes `OWNER`,
- only owner/manager can assign or deactivate store users,
- the last owner should not be removed.

### Why it matters

This aggregate is the local authorization boundary. Xolo can say who the user is, but this aggregate says what that user can do inside a store.

## Catalog aggregate

### Aggregate root

- `Product`

### Related roots and entities

- `Brand` is its own small aggregate root,
- `Category` is its own small aggregate root,
- `ProductVariant` is conceptually part of the product aggregate.

### Responsibilities

- organize products under categories and brands,
- define sellable variants,
- expose SKU-based lookup.

### Important invariants

- variant price must be positive,
- SKU must be unique,
- `ProductVariant.units_per_pack` must be ≥ 1 (BR-CA-05),
- product status controls whether a product is effectively sellable.

### Shared inventory fields (added in v0.0.1a3)

`Product` carries `inventory_type` (`per_variant` or `shared`). `ProductVariant` carries `units_per_pack` (integer ≥ 1, defaults to 1). For a `shared` product, all variants draw from the same base-unit pool keyed by `(product_id, store_id)`. Selling one pack deducts `quantity × units_per_pack` base units from the shared pool (BR-CI-08).

`base_unit_label` (optional string on `Product`) names the base unit for display purposes (e.g., "egg" or "unit").

### Practical note

Variants live in their own collection. That is a storage choice, not a denial of the conceptual aggregate relationship.

## Inventory aggregate

### Aggregate root

- `InventoryItem`

### Related records

- `InventoryEvent`
- `InventorySnapshot`

### Responsibilities

- represent current stock for a specific scope (variant or product pool) in a specific store,
- record stock mutations as events,
- support snapshots.

### Important invariants

- `quantity_on_hand` must not go negative (BR-IN-01),
- stock changes are represented as events (BR-IN-02),
- event processing is the only path intended to mutate current stock (BR-IN-03).

### Shared inventory key change (v0.0.1a3)

`InventoryItem`, `InventoryEvent`, and `InventorySnapshot` are no longer keyed solely by `variant_id`. They now carry `inventory_scope` (`variant` or `product`) and `scope_id` (variant UUID for per-variant, product UUID for shared). A `shared` product has exactly one `InventoryItem` per store, keyed by `(product_id, store_id)`. All legacy records default to `scope=variant`.

Available stock for shared variants is `floor(pool.quantity_on_hand / variant.units_per_pack)` (BR-CI-10).

### Why this aggregate is special

Inventory is the most event-oriented part of the application. The current state and the change log are both first-class concepts.

## Shift aggregate

### Aggregate root

- `Shift`

### Internal entities

- `ShiftSnapshot`

### Responsibilities

- represent a worker's store shift,
- track opening and closing cash,
- block invalid close operations,
- produce shift snapshots.

### Important invariants

- one open shift per worker per store,
- a shift cannot close while inventory events are pending,
- closing cash must be supplied before close.

### Cross-aggregate interactions

- sales belong to a shift,
- closing a shift depends on inventory state.

## Sale aggregate

### Aggregate root

- `Sale`

### Internal entities

- `SaleItem`

### Responsibilities

- represent the commercial transaction,
- lock pricing at the time of sale,
- compute totals,
- connect the sale to a shift and optional promotion,
- support voiding.

### Important invariants

- sale requires an open shift,
- line item prices are immutable after sale creation,
- only one promotion may be applied,
- totals must satisfy the formula used by the service,
- voiding emits compensating inventory events.

### Cross-aggregate interactions

- reads catalog variants,
- checks inventory,
- requires shift state,
- applies promotion logic,
- feeds payment and invoice generation later.

### Embedded payment and invoice records

Within the current architecture, `Payment` and `Invoice` are documented best as records inside the **sale aggregate boundary**.

### Main records

- `Payment`
- `Invoice`

### Responsibilities

- ensure the payment amount matches the sale total,
- attach payment completion data to the sale,
- generate the invoice as part of sale completion.

### Important invariants

- payment amount must equal `Sale.total`,
- invoice is created from the sale completion flow,
- invoice identity is unique and linked one-to-one to a sale.

## Promotion aggregate

### Aggregate root

- `Promotion`

### Internal entities

- `PromotionUsage`

### Responsibilities

- define discount rules,
- validate promotion applicability,
- compute discount amount,
- track usage.

### Important invariants

- promotion must be active and within date range,
- minimum subtotal must be met,
- usage caps must be respected,
- discount must never exceed subtotal.

### Why this aggregate is a good DDD example

The rule-heavy method `calculate_discount()` lives on the model itself, which is exactly where many domain-oriented systems would place that logic.

## Aggregate interaction map

```text
Xolo user -> UserProfile
UserProfile -> StoreUser -> Store
Store + ProductVariant + InventoryItem + Shift -> Sale
Sale -> embedded Payment -> embedded Invoice
Sale + Store -> PromotionUsage / Promotion
Sale + Adjustment -> InventoryEvent -> InventoryItem
Shift close -> ShiftSnapshot
```

## Aggregate design summary

The current aggregate design is strongest where:

- invariants are explicit,
- a root clearly owns a lifecycle,
- services orchestrate multiple repositories without pushing business logic into controllers.

The design is least pure where storage normalization spreads a conceptual aggregate across multiple collections, but the domain intent remains clear enough to work effectively with DDD concepts.

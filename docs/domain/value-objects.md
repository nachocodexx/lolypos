# Value Objects

Value objects are one of the clearest DDD concepts used in LolyPos. They give names, validation, and invariants to values that would otherwise be loose primitives.

## What a value object means here

In this codebase a value object should have one or more of these properties:

- it represents a domain concept rather than a generic primitive,
- it enforces validation,
- it is immutable,
- equality is based on its value,
- it helps the rest of the domain speak clearly.

## `Money`

Defined in `src/lolypos/shared/domain/value_objects.py`.

### Shape

| Field | Type | Rules |
| --- | --- | --- |
| `amount` | `Decimal` | Must be greater than or equal to `0` |

### Behavior

`Money` is immutable (`frozen=True`) and supports:

- addition,
- subtraction,
- comparison,
- `Money.zero()`.

### Why it matters

Money is more expressive than a raw decimal because it captures the invariant that monetary values in this system must not become negative through normal domain operations.

### Current usage

The codebase still uses many raw `Decimal` fields directly in models and DTOs:

- `opening_cash_amount`
- `closing_cash_amount`
- `subtotal`
- `discount_total`
- `tax_total`
- `total`
- `amount`

So `Money` exists as a strong domain type, but it is not yet used everywhere that a money concept appears. It is best read as a **shared domain primitive ready for broader adoption**.

## `SKU`

Defined in `src/lolypos/shared/domain/value_objects.py`.

### Shape

| Field | Type | Rules |
| --- | --- | --- |
| `value` | `str` | Trimmed, uppercased, cannot be empty |

### Behavior

- immutable,
- normalized to uppercase,
- rejects empty strings.

### Domain meaning

`SKU` is the sellable identifier for a `ProductVariant`. In this system it is not just a display field:

- it supports barcode-style lookup,
- it is globally unique,
- it is central to the POS experience.

Even where DTOs still expose `sku` as a string, the value object explains the expected invariant.

## `UPC`

Defined in `src/lolypos/shared/domain/value_objects.py`.

### Shape

| Field | Type | Rules |
| --- | --- | --- |
| `value` | `str` | Digits only, 12 digits for UPC-A or 13 digits for EAN-13 |
| `barcode_type` | `BarcodeType` | Auto-detected from the code length |

### Behavior

- immutable,
- distinguishes `UPC_A` from `EAN_13`,
- validates length and digit-only content,
- supports check-digit validation,
- can convert UPC-A values to EAN-13.

### Domain meaning

`UPC` is the barcode-oriented identifier for a sellable catalog variant. It complements `SKU`: SKU is the internal sellable identifier, while UPC/EAN represents the external barcode a scanner may read.

### Current usage

The catalog context already uses `UPC` in variant creation, persistence mapping, and API responses.

## `Slug`

Defined in `src/lolypos/shared/domain/value_objects.py`.

### Shape

| Field | Type | Rules |
| --- | --- | --- |
| `value` | `str` | Must match lowercase alphanumeric plus hyphen format |

### Behavior

- immutable,
- enforces URL-safe category identifiers,
- rejects invalid characters.

### Domain meaning

The slug is the stable identifier for categories in URLs or external references. It prevents category naming concerns from leaking into routing and lookup logic.

## `StockLevel`

Defined in `src/lolypos/shared/domain/value_objects.py`.

### Shape

| Field | Type | Rules |
| --- | --- | --- |
| `quantity_on_hand` | `int` | Must be greater than or equal to `0` |
| `reorder_point` | `int` | Must be greater than or equal to `0` |

### Behavior

- immutable,
- exposes `is_low_stock`,
- applies stock deltas safely,
- rejects updates that would make stock negative.

### Domain meaning

`StockLevel` captures the operational state of inventory in a way that keeps low-stock semantics close to the domain rather than scattering that logic across handlers or responses.

## `SaleTotals`

Defined in `src/lolypos/shared/domain/value_objects.py`.

### Shape

| Field | Type |
| --- | --- |
| `subtotal` | `Money` |
| `discount_total` | `Money` |
| `tax_total` | `Money` |
| `total` | `Money` |

### Behavior

- immutable,
- enforces `total = subtotal - discount_total + tax_total`,
- prevents discounts from exceeding subtotal.

### Domain meaning

`SaleTotals` is one of the clearest examples of a value object carrying a core business invariant.

## Enum-backed value objects

The code also uses a large set of enums as named domain values. These are not implemented as Pydantic models like `Money`, `SKU`, and `Slug`, but they still behave as value-level domain concepts.

## Store and identity enums

| Enum | Values |
| --- | --- |
| `StoreStatus` | `active`, `inactive` |
| `StoreRole` | `owner`, `manager`, `worker` |
| `StoreUserStatus` | `active`, `inactive` |

These values are central to authorization and store lifecycle behavior.

## Shift enums

| Enum | Values |
| --- | --- |
| `ShiftStatus` | `open`, `closed` |
| `ShiftSnapshotTrigger` | `shift_close`, `scheduled`, `manual` |

These values make shift lifecycle state explicit instead of relying on loose strings.

## Catalog enums

| Enum | Values |
| --- | --- |
| `ProductStatus` | `draft`, `active`, `inactive`, `discontinued` |

This enum makes catalog lifecycle decisions explicit in both DTOs and services.

## Inventory enums

| Enum | Values |
| --- | --- |
| `InventoryEventType` | `sale`, `restock`, `adjustment`, `void`, `transfer` |
| `InventoryEventStatus` | `pending`, `processed`, `failed` |
| `InventoryType` | `per_variant`, `shared` |
| `InventoryScope` | `variant`, `product` |

These enums are important because inventory is event-driven. They describe both **what happened** and **whether the event has already been applied**.

`InventoryType` is set on `Product` and controls whether each variant tracks its own stock (`per_variant`, the default) or all variants draw from a single base-unit pool keyed by `product_id` (`shared`).

`InventoryScope` is stored on every `InventoryItem`, `InventoryEvent`, and `InventorySnapshot`. `VARIANT` means the item is keyed by a `variant_id`; `PRODUCT` means the item is a shared pool keyed by a `product_id`. All existing data is `per_variant` with scope `VARIANT` by default.

## Sales and payment enums

| Enum | Values |
| --- | --- |
| `SaleStatus` | `completed`, `voided`, `refunded` |
| `PaymentMethod` | `cash`, `card`, `transfer`, `other` |
| `PaymentStatus` | `completed`, `failed`, `refunded` |
| `InvoiceStatus` | `issued`, `void` |

These values encode transactional state and payment intent more safely than free-form strings.

## Promotion enums

| Enum | Values |
| --- | --- |
| `PromotionType` | `percentage`, `fixed_amount` |
| `PromotionStatus` | `active`, `inactive`, `expired` |

These enums are directly tied to the discount rules in `Promotion.calculate_discount()`.

## Related infrastructure types

These are not classic value objects, but they are shared domain infrastructure that supports them.

## `PyObjectId`

`PyObjectId` wraps MongoDB `ObjectId` so Pydantic models can:

- validate string IDs,
- serialize IDs as strings,
- accept both `ObjectId` and string input.

This is critical because the external API speaks string IDs while persistence uses Mongo object IDs.

## `Document`

`Document` is the shared base class for persisted models. It is not a value object, but it provides:

- JSON encoding for `ObjectId`,
- alias support,
- `to_mongo()` dumping.

## Design takeaway

The current codebase uses value objects in two ways:

1. **explicitly**, through `Money`, `SKU`, `UPC`, `Slug`, `StockLevel`, and `SaleTotals`,
2. **pervasively**, through enums that encode domain meaning.

This is already useful, but there is room to push the pattern further by replacing more raw `str` and `Decimal` fields with richer domain types over time.

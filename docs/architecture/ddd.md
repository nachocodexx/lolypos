# DDD in LolyPos

LolyPos is **DDD-inspired**, not a strict textbook DDD implementation. The structure clearly uses bounded contexts, aggregates, entities, and value objects, but it also makes pragmatic tradeoffs for a FastAPI + MongoDB application.

## Bounded contexts

The strongest DDD signal in this repository is the bounded-context layout:

- identity
- store
- catalog
- inventory
- shift
- sale
- promotion

Each active context keeps its own `api/`, `application/`, `domain/`, and `infrastructure/` layers. That separation keeps the language of each subdomain focused.

## Ubiquitous language

The current code and docs consistently use domain terms such as:

- store
- store user
- shift
- product variant
- inventory event
- sale item
- promotion usage

That matters because the same terms appear in:

- HTTP routes,
- DTO names,
- document names,
- business rules,
- logs.

## Entities

An **entity** is a domain object defined by identity rather than only by value.

Examples in this codebase:

- `Store`
- `StoreUser`
- `Product`
- `ProductVariant`
- `InventoryItem`
- `InventoryEvent`
- `Shift`
- `ShiftSnapshot`
- `Sale`
- `SaleItem`
- `Payment`
- `Invoice`
- `Promotion`
- `PromotionUsage`

These objects matter because the business tracks them over time and because they have stable identifiers.

## Value objects

A **value object** is defined by its value and invariants, not by an identity that the business tracks over time.

The clearest value objects in the code are:

- `Money`
- `SKU`
- `UPC`
- `Slug`
- `StockLevel`
- `SaleTotals`
- enum-based domain values such as `StoreRole`, `SaleStatus`, `PaymentMethod`, and `PromotionType`

The core value objects are implemented as immutable dataclasses and enforce invariants directly in the domain layer.

## Aggregates and aggregate roots

An **aggregate** is a boundary around related domain objects that should be modified consistently. The **aggregate root** is the object through which the rest of the system talks to that boundary.

### Current aggregate roots

| Aggregate root | Why it is a root |
| --- | --- |
| `UserProfile` | The entry point for local user settings sections and local user presence |
| `Store` | The store is the business root for local user assignment |
| `Product` | The product is the catalog root even though variants are stored separately |
| `InventoryItem` | The current stock record is the authoritative stock state per variant and store |
| `Shift` | A shift owns its lifecycle and snapshot creation |
| `Sale` | A sale owns its line items, totals, status, and promotion association |
| `Promotion` | A promotion owns discount rules and usage semantics |

### Aggregates that are conceptual rather than perfectly physical

The implementation uses MongoDB, but not every aggregate is stored as one physical document.

Examples:

1. **Product / ProductVariant**
   - DDD-wise, variants belong to the product concept.
   - Implementation-wise, variants are in their own collection for SKU lookup and direct querying.

2. **Store / StoreUser**
   - DDD-wise, store users belong to store authorization.
   - Implementation-wise, `StoreUser` is stored in a separate collection.

3. **Sale / Payment / Invoice**
   - The payment flow is tightly coupled to sales.
   - `Payment` and `Invoice` live inside the sale aggregate boundary in the current domain model and are surfaced through the sale API.

This is a practical compromise: aggregate boundaries are modeled in the code and use cases even when storage is normalized across collections.

## Invariants

DDD becomes concrete when invariants are visible in code.

Important current invariants include:

- one open shift per worker per store,
- a sale must belong to an open shift,
- sale totals must satisfy `total = subtotal - discount_total + tax_total`,
- only one promotion per sale,
- stock must not go below zero,
- payment amount must equal sale total,
- promotion discount must not exceed subtotal.

These invariants are enforced in a mix of places:

- **application use cases** for orchestration rules,
- **models** for rules that naturally belong to a type,
- **DTO validation** for request-shape and primitive validation.

## Where behavior lives

### In application use cases

Most cross-aggregate business rules live in use cases because they need multiple repositories:

- store use cases
- shift use cases
- sale use cases
- inventory use cases

That is where cross-aggregate coordination happens.

### In models

The clearest model-owned rule today is:

- `Promotion.calculate_discount()`

That is a good DDD signal because discount calculation belongs to the promotion concept itself.

## Repositories

Repositories are intentionally thin. They should:

- query MongoDB,
- load and save documents,
- return `Result` values.

They should not own business workflows. That separation keeps domain behavior concentrated in domain types and application use cases.

## DTOs versus domain models

The project keeps a clear distinction between:

- **document models**, which represent persisted domain state,
- **DTOs**, which represent API input/output.

That separation is important in DDD-friendly systems because HTTP concerns and persistence concerns should not completely define the domain language.

## Where the implementation diverges from ideal DDD

The current architecture is clean, but not purely domain-centric in every detail.

### 1. Use-case orchestration is sometimes heavy

The sale application layer depends on many repositories. That is reasonable in a real POS backend, but it means some business processes are more orchestration-heavy than aggregate-root-heavy.

### 2. Some role checks live in routers

Authorization is mostly consistent, but not completely centralized in one domain policy layer. Some endpoints use dependency-based checks, and some do role resolution inline.

### 3. Event processing is exposed as an endpoint

Inventory processing behaves like a background workflow, but the current implementation exposes it through `/inventory/process`. That is operationally practical, but it blurs the line between domain processing and administrative execution.

### 4. Some conceptual aggregates are stored across multiple collections

That is normal in Mongo or mixed persistence strategies, but it means the storage layout does not always match the conceptual aggregate as cleanly as a textbook example would.

## Practical DDD reading of this codebase

If you are extending the project, the safest interpretation is:

1. Treat **bounded contexts** as real boundaries.
2. Treat **application use cases** as the main location for invariants that span multiple repositories.
3. Treat **value objects and enums** as the language of the domain.
4. Treat **document models** as the persisted state of entities and aggregate roots.
5. Treat **API routers** as transport adapters, not business rule owners.

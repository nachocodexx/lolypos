# Architecture Overview

## System services

The Vue UI is served by Nginx. Browser requests under `/api/` reach the FastAPI service through the Nginx proxy. The API stores POS data in its MongoDB instance and calls the external Xolo service for authentication and authorization. Xolo has its own MongoDB instance and Redis cache. The root Compose file connects these services and pins the Xolo image version.

```mermaid
flowchart LR
  Browser --> UI[Vue UI and Nginx]
  UI --> API[FastAPI]
  API --> POSDB[(LolyPos MongoDB)]
  API --> Xolo[Xolo API]
  Xolo --> XoloDB[(Xolo MongoDB)]
  Xolo --> Redis[(Redis)]
```

## Runtime shape

`src/lolypos/server.py` is the application composition root.

At startup the FastAPI lifespan:

1. connects to MongoDB,
2. retries until the database is available,
3. creates indexes,
4. registers the bounded-context routers,
5. closes the Mongo connection on shutdown.

The API prefix defaults to `/api/v1`.

Configuration is loaded early through `src/lolypos/shared/envs/bootstrap.py`:

1. `LOLYPOS_ENV_FILE_PATH` if present,
2. otherwise the repository `.env`,
3. with real process environment variables still taking precedence over dotenv values.

## Main building blocks

| Layer | Responsibility |
| --- | --- |
| API router | Parse HTTP input, invoke use cases, return schemas or raise HTTP exceptions |
| Application | Own use cases and command orchestration |
| Domain | Own aggregates, invariants, value objects, and domain exceptions |
| Infrastructure | Own Mongo documents and repository implementations |
| Shared | `Document`, `PyObjectId`, enums, value objects, env bootstrap, and structured logging |
| Auth dependencies | Validate Xolo token and enforce store roles |

Every bounded context follows the same module structure:

```text
domain/
application/
infrastructure/
api/
```

That consistency is one of the strongest architectural patterns in the repository.

## Bounded contexts and responsibilities

### Identity

The identity context is intentionally small. It does not own passwords or licenses, and in `xolo` mode it does not own JWT issuance either. It owns:

- local `UserProfile` records,
- cached local identity fields such as first name, last name, and email,
- user-specific local settings organized into nested sections,
- the link between Xolo's user key and the local profile.

### Store

The store context owns the business notion of a POS store and the assignment of users to stores through `StoreUser`. This is where local authorization really becomes concrete.

### Catalog

Catalog owns reference data for what can be sold:

- brands,
- categories,
- products,
- product variants.

`ProductVariant` is the sellable unit and the SKU lookup target. The catalog context now also exposes a UI-oriented read surface for active products, enriching product data with category and brand labels plus UPC lookup support.

### Inventory

Inventory tracks stock per variant and per store. Its most important architectural choice is that stock is handled through an **event log**:

- `InventoryEvent` captures stock mutations,
- `InventoryItem` stores current stock,
- `InventorySnapshot` captures historical points in time.

### Shift

Shift owns cashier sessions:

- opening cash,
- closing cash,
- open versus closed status,
- closing snapshots.

### Sales

Sales owns the transaction itself:

- sale header,
- embedded line items,
- locked sale-time pricing,
- promotion association,
- void logic.

### Promotion

Promotion owns:

- promotion metadata,
- discount calculation rules,
- usage records.

## Authentication and authorization flow

The authentication flow is split across the configured backend and LolyPos:

1. the client authenticates through `/profile/signin`,
2. in `xolo` mode, LolyPos delegates that signin to **Xolo**,
3. identity also exposes `/profile/logout`, `/profile/me`, and `/profile/me/settings`,
4. in `default` mode, LolyPos issues a local dev JWT,
5. the request reaches LolyPos with `Authorization: Bearer <token>`,
6. the request may also include `Temporal-Secret-Key`,
7. `src/lolypos/api/guards.py:get_current_user` validates the token via the active auth backend,
8. LolyPos finds or creates the local `UserProfile`,
9. store-protected routes stay guarded at the FastAPI route boundary, but the guard delegates authorization through the shared authorization adapter.

This means:

- **identity** is externally backed by default, with an optional local dev signin mode,
- **identity settings** are local and exposed separately from the full profile when needed,
- **store authorization** is ABAC-backed in `xolo` mode and local-role-backed in `default` mode behind the same guard contract,
- **licenses** are external,
- **user settings** are local and embedded inside `UserProfile` as a structured settings model.

## Request flow

The typical request path is:

```text
HTTP request
  -> FastAPI router in src/lolypos/contexts/*/api/router.py
  -> dependency injection from src/lolypos/api/guards.py and src/lolypos/api/deps.py
  -> application use case
  -> domain + infrastructure repository work
  -> domain result returned upward
  -> router maps domain objects to response schemas / raises HTTP exception
```

The `option` library is still central to the older parts of the codebase and the project conventions, but the active context architecture mostly uses domain exceptions and explicit use-case orchestration instead of HTTP exceptions inside domain logic.

## Cross-context flows

## Store creation

When a store is created:

1. the create-store use case builds the `Store`,
2. it automatically creates a `StoreUser` for the actor,
3. that user becomes the local `OWNER`,
4. a matching store-owner authorization policy is created,
5. the store is then persisted with the policy identifier attached to the owner assignment.

## Owner-managed staff creation

When an owner creates a manager or worker:

1. the request stays inside the store context,
2. application logic provisions the external auth account through the shared provisioning abstraction,
3. the matching local `UserProfile` is created or synced,
4. the new user is assigned into the store as `manager` or `worker`,
5. a store-scoped ABAC policy is created for that staff member.

This is the bridge between identity and authorization.

## Sale creation

The sale use cases are the most orchestration-heavy part of the codebase.

They coordinate:

- `ShiftRepository` to verify the shift is open,
- `CatalogRepository` to resolve variants,
- `InventoryRepository` to verify stock,
- `PromotionRepository` to resolve and apply a promotion,
- `SaleRepository` to persist the sale,
- `InventoryRepository` again to emit stock events,
- `PromotionRepository` again to record promotion usage.

That makes the sale application layer the clearest example of orchestration across multiple bounded contexts.

## Inventory processing

Inventory does not update current stock directly during every business action.

Instead:

1. a sale or manual adjustment creates an `InventoryEvent`,
2. `/inventory/process` runs the process-pending-events use case,
3. pending events are applied to `InventoryItem.quantity_on_hand`,
4. events are marked processed.

This is the most event-driven part of the design.

## Payment and invoice flow

Sale completion currently handles payment and invoice creation by:

1. loads the sale,
2. checks the payment amount equals `Sale.total`,
3. creates the embedded `Payment`,
4. generates the embedded `Invoice`.

Payment and invoice generation are therefore coupled to the sale flow in the current implementation rather than exposed as a standalone payment context/router.

## Persistence model

All domain documents inherit from `Document`, which provides:

- alias-aware model dumping,
- `ObjectId` JSON encoding,
- support for `PyObjectId`.

Mongo collection names are centralized in `src/lolypos/db/constants.py`.

Indexes are created on startup in `lolypos.db.create_indexes()`. Important examples:

- unique `external_user_id` for `user_profiles`,
- unique `sku` for `product_variants`,
- unique `(variant_id, store_id)` for `inventory_items`,
- unique `(store_id, code)` for `promotions`,
- unique `sale_id` for `invoices`.

## Key implementation quirks to keep in mind

1. `lolypos/run_local.sh` starts the API on port `40000`, while the root Compose stack exposes it on `127.0.0.1:20000`.
2. `require_store_role()` depends on a `store_id` path parameter being present.
3. Role checks are not fully uniform; some endpoints use `require_store_role(...)`, and some do inline checks inside handlers or use cases.
4. Inventory processing is manual in the current API: the system exposes a route to process events instead of running a separate background worker process.
5. Structured logging is centralized in `lolypos.log`, with boundary-focused debug coverage in application/repository layers and summary-oriented file output controlled through `LOLYPOS_LOG_*`.

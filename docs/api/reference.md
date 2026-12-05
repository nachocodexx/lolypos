# API Reference

All routes are mounted under the default API prefix:

```text
/api/v1
```

Authentication normally uses:

- `Authorization: Bearer <token>`
- optional `Temporal-Secret-Key`

Swagger UI's **Authorize** button uses the `/profile/signin` OAuth2 password-form endpoint to obtain the bearer token. When the Xolo backend returns a temporal secret, copy that value into the `Temporal-Secret-Key` authorization field in `/docs`.

Most routes depend on `get_current_user`. Store-scoped routes use route-level guards that delegate authorization through the shared resource/store guard factory.

The active auth dependencies live in `src/lolypos/api/guards.py`, and their supporting dependency factories live in `src/lolypos/api/deps.py`.

## Identity

Base path: `/profile`

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/profile/signin` | OAuth2 password form (`username`, `password`, optional `scope`) | `SignInResponse` | none | Returns `access_token`, `token_type`, and optional `temporal_secret` |
| `GET` | `/profile/me` | none | `UserProfileResponse` | `get_current_user` | Returns the local user profile including cached first name, last name, and email |
| `GET` | `/profile/me/settings` | none | `ProfileSettingsResponse` | `get_current_user` | Returns only the structured local settings document |
| `PATCH` | `/profile/me/settings` | `SettingsPatchRequest` | `UserProfileResponse` | `get_current_user` | Applies a partial settings update and returns the updated profile |
| `POST` | `/profile/logout` | none | `LogoutResponse` | `get_current_user` | Best-effort server-side logout; `revoked` reports whether the backend revoked the current session |

## Store

Base path: `/stores`

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/stores` | `CreateStoreRequest` | `StoreResponse` | `get_current_user` | Creates a store and auto-assigns creator as owner |
| `GET` | `/stores` | none | `list[StoreResponse]` | `get_current_user` | Lists the current user's stores |
| `GET` | `/stores/{store_id}` | none | `StoreResponse` | `require_store_access(store:read)` | Gets a single store for an authorized member |
| `PATCH` | `/stores/{store_id}` | `UpdateStoreRequest` | `StoreResponse` | `require_store_access(store:update)` | Updates store data |
| `POST` | `/stores/{store_id}/staff` | `CreateStoreStaffRequest` | `StoreUserResponse` | `require_store_access(store:provision_staff)` | Owner-only flow that creates a new auth account + local profile + store membership |
| `POST` | `/stores/{store_id}/users` | `AssignUserRequest` | `StoreUserResponse` | `require_store_access(store:manage_users)` | Assigns a user to the store and creates the matching authorization policy |
| `DELETE` | `/stores/{store_id}/users/{user_profile_id}` | none | `204 No Content` | `require_store_access(store:manage_users)` | Removes a store user and deletes the matching authorization policy |

## Catalog

Base path: `/catalog`

## Brands

| Method | Path | Request body | Response | Auth |
| --- | --- | --- | --- | --- |
| `POST` | `/catalog/brands` | `CreateBrandRequest` | `BrandResponse` | `get_current_user` |

## Categories

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/catalog/categories` | `CreateCategoryRequest` | `CategoryResponse` | `get_current_user` | Accepts optional `parent_id` |

## Products

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `GET` | `/catalog/products` | none | `CatalogProductPageResponse` | `get_current_user` | Lists active products for the UI with pagination and brand/category labels |
| `POST` | `/catalog/products` | `CreateProductRequest` | `ProductResponse` | `get_current_user` | Creates a product, typically starting in `draft` |
| `POST` | `/catalog/products/{product_id}/activate` | none | `ProductResponse` | `get_current_user` | Activates a product that has an active variant |
| `POST` | `/catalog/products/{product_id}/discontinue` | none | `ProductResponse` | `get_current_user` | Discontinues a product |

## Variants

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/catalog/products/{product_id}/variants` | `AddVariantRequest` | `VariantResponse` | `get_current_user` | Creates the sellable unit, with optional UPC/EAN and weight |
| `PATCH` | `/catalog/products/{product_id}/variants/{variant_id}/price` | `UpdateVariantPriceRequest` | `VariantResponse` | `get_current_user` | Updates a variant price |
| `DELETE` | `/catalog/products/{product_id}/variants/{variant_id}` | none | `204 No Content` | `get_current_user` | Deactivates a variant |
| `GET` | `/catalog/products/sku/{sku}` | none | `VariantResponse` | `get_current_user` | Direct SKU lookup |
| `GET` | `/catalog/products/upc/{upc}` | none | `CatalogProductItemResponse` | `get_current_user` | Direct UPC lookup using the enriched UI-oriented product shape |

## Inventory

Base path: `/inventory`

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/inventory/events` | `RegisterEventRequest` | `InventoryEventResponse` | `get_current_user` | Creates a pending stock event |
| `POST` | `/inventory/replenish` | `ReplenishInventoryRequest` | `InventoryEventResponse` | `require_store_access(catalog:manage)` | Owner replenish shortcut — emits a RESTOCK event |
| `POST` | `/inventory/process?store_id=...` | none | `ProcessResultResponse` | `get_current_user` | Processes pending events for a store |
| `GET` | `/inventory/{scope_id}/{store_id}?inventory_scope=variant` | none | `InventoryItemResponse` | `require_store_access(catalog:read)` | Get inventory item by scope_id and store; pass `inventory_scope=product` for a shared pool |
| `PATCH` | `/inventory/{scope_id}/{store_id}/reorder-point` | `SetReorderPointRequest` | `InventoryItemResponse` | `require_store_access(catalog:manage)` | Updates the low-stock threshold |
| `POST` | `/inventory/{scope_id}/{store_id}/snapshot` | `TakeSnapshotRequest` | `dict` | `require_store_access(catalog:manage)` | Creates an inventory snapshot for the item |

### Shared inventory notes

For shared products (`inventory_type=shared`), all stock events target the product pool rather than individual variants. Pass `"inventory_scope": "product"` and `"scope_id": "<product_id>"` in the request body. The `current_stock` returned by catalog endpoints for shared products is `floor(pool.quantity_on_hand / variant.units_per_pack)` — i.e., how many packs of that size can still be sold.

## Notifications

Base path: `/stores/{store_id}/notifications`. Every endpoint requires `store:read` access and always scopes records to the authenticated user. The inbox returns newest first with an opaque cursor and a server cutoff for bulk actions.

| Method | Path suffix | Request | Response |
| --- | --- | --- | --- |
| `GET` | `/` | `cursor`, `limit` (1–100) | Items, next cursor, cutoff, unseen/unread counts |
| `GET` | `/counts` | none | Unseen and unread counts |
| `POST` | `/seen-all` | `{ "cutoff": "<ISO timestamp>" }` | Updated counts |
| `POST` | `/read-all` | `{ "cutoff": "<ISO timestamp>" }` | Updated counts |
| `POST` | `/{notification_id}/read` | none | Updated counts |
| `GET` | `/push-config` | none | Whether Web Push is enabled and its public key |
| `GET` | `/push-subscriptions/status` | `endpoint` query | Subscription state for this user and store |
| `POST` | `/push-subscriptions` | Browser subscription endpoint and optional keys | Subscribed state |
| `POST` | `/push-subscriptions/remove` | Browser subscription endpoint | Unsubscribed state |

Personal and combined inbox base path: `/notifications/me`. These endpoints derive the recipient from the signed-in user. An optional `store_id` query includes that one currently authorized active store alongside personal notices; without it, only personal notices are included. A revoked or inactive store selection is denied, while personal notices remain available without a store. Counts have `total`, `active_store`, and `personal` groups, each containing `unseen` and `unread`. Items identify `scope` as `personal` or `store`.

| Method | Path suffix | Request | Response |
| --- | --- | --- | --- |
| `GET` | `/` | Optional `store_id`, `cursor`, `limit` (1–100) | Items, next cursor, server cutoff, grouped counts |
| `GET` | `/counts` | Optional `store_id` | Grouped unseen/unread counts |
| `POST` | `/seen-all` | Optional `store_id`; `{ "cutoff": "<ISO timestamp>" }` | Updated grouped counts |
| `POST` | `/read-all` | Optional `store_id`; `{ "cutoff": "<ISO timestamp>" }` | Updated grouped counts |
| `POST` | `/{notification_id}/read` | Optional `store_id` | Updated grouped counts |
| `GET` | `/{notification_id}` | Optional `store_id` | Recipient-authorized full notice; deleted inventory target has no action |

For an individual store notice, pass its matching `store_id`; without a store selector, individual actions reach personal notices only. All seen/read actions use the signed-in recipient and preserve existing timestamps. A notice delivered after the server cutoff stays new. The existing `/stores/{store_id}/notifications` routes remain available.

Enabled inventory alerts require a positive reorder point. Positive stock at or below that point creates the low-stock stage; zero stock creates a separate out-of-stock stage. A reorder point of zero or null disables both. One active episode is kept per store and inventory pool until stock rises above its positive point. Each recipient has separate seen/read state.

## Shift

Base path: `/shifts`

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/shifts/open` | `OpenShiftRequest` | `ShiftResponse` | `get_current_user` | Opens a shift for the current user |
| `GET` | `/shifts/{shift_id}` | none | `ShiftResponse` | `get_current_user` | Retrieves a shift |
| `POST` | `/shifts/{shift_id}/close` | `CloseShiftRequest` | `ShiftResponse` | `get_current_user` | Closes a shift; blocked if inventory events are pending |

## Sales

Base path: `/sales`

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/sales` | `CreateSaleRequest` | `SaleResponse` | `get_current_user` | Requires open shift, validates stock, may apply promotion |
| `GET` | `/sales/{sale_id}` | none | `SaleResponse` | `get_current_user` | Retrieves a sale |
| `GET` | `/sales/shift/{shift_id}` | none | `list[SaleResponse]` | `get_current_user` | Lists sales by shift |
| `POST` | `/sales/{sale_id}/void` | none | `SaleResponse` | `get_current_user` | Voids the sale and returns the updated sale including embedded payment/invoice state |

## Promotion

Base path: `/promotions`

| Method | Path | Request body | Response | Auth | Notes |
| --- | --- | --- | --- | --- | --- |
| `POST` | `/promotions` | `CreatePromotionRequest` | `PromotionResponse` | `get_current_user` | Store-scoped creation |
| `GET` | `/promotions/{promotion_id}` | none | `PromotionResponse` | `get_current_user` | Fetches a promotion by id |
| `POST` | `/promotions/{promotion_id}/deactivate` | none | `PromotionResponse` | `get_current_user` | Deactivates a promotion |
| `POST` | `/promotions/validate` | `ValidatePromotionRequest` | `ValidatePromotionResponse` | `get_current_user` | Validates whether a promotion can be applied to a subtotal |

## How to add new staff

Only a store **owner** can run this flow. The endpoint creates the auth account, the local user profile, and the store membership in one request.

**1. Sign in as the store owner**

```
POST /profile/signin
Content-Type: application/x-www-form-urlencoded

username=<owner_username>&password=<owner_password>
```

Copy the returned `access_token` and send it as `Authorization: Bearer <token>` on every subsequent request.

**2. Call the staff provisioning endpoint**

```
POST /stores/{store_id}/staff
Authorization: Bearer <token>
Content-Type: application/json

{
  "first_name": "Ana",
  "last_name": "García",
  "email": "ana@example.com",
  "username": "ana.garcia",
  "password": "trabajador",
  "confirm_password": "trabajador",
  "role": "WORKER"
}
```

**3. Choose the correct role**

| Role | What it can do |
| --- | --- |
| `MANAGER` | Everything a worker can do, plus open/close any shift, manage catalog, replenish inventory, and view analytics |
| `WORKER` | Open and close their own shift, create sales, apply promotions — no catalog or analytics access |

`OWNER` cannot be assigned here; a user becomes owner only when they create the store.

**4. About the password**

For simplicity the default password for new staff accounts is `trabajador`. Ask the employee to change it on first login through the profile settings endpoint (`PATCH /profile/me/settings`) or through the client app.

**5. Confirm the response**

A `201 Created` response returns a `StoreUserResponse` with the new member's `user_profile_id`, `username`, `role`, and `status`. The account is immediately active and the employee can sign in using the username and password you set.

---

## Authorization notes

## `get_current_user`

This dependency:

1. extracts the bearer token,
2. optionally reads `Temporal-Secret-Key`,
3. validates the request against Xolo,
4. loads or creates the local `UserProfile`.

Implementation: `src/lolypos/api/guards.py`

## `require_store_access(...)`

This factory is used when the route includes a `store_id` path parameter and store-scoped authorization must be evaluated for a specific action such as read, update, or user management.

Implementation: `src/lolypos/api/guards.py`

## Behavioral notes

1. **Inventory processing is explicit.** Creating an inventory adjustment or a sale-side event does not automatically apply the delta to `quantity_on_hand`; processing is a separate step.
2. **Store auth keeps the route guard boundary.** The route still uses FastAPI `Depends(...)` guards, but the guard evaluates access through the shared authorization adapter. In `xolo` mode that means ABAC evaluation; in `default` mode it falls back to local store-role evaluation.
3. **Signup stays generic.** A user becomes owner only when they create a store; owner-managed staff creation is a separate store-scoped flow.
3. **Payments and invoices are embedded in sales.** The `SaleResponse` includes `payment` and `invoice` objects instead of exposing standalone `/payments` endpoints.
4. **Promotions are applied in the sale flow.** Promotion validation is not a separate checkout service.

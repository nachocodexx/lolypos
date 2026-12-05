# Notification domain and bell proposal

> Archived source reference. Active status and story criteria live in [core notifications](initiative-notifications-platform/epic-core-notifications/epic-core-notifications.md) and the [master board](backlog/tickets.toml). Historical “Repository evidence” notes below predate the first implementation and require code verification before reuse.

Status: first implementation in the workspace. The reusable model, recipient inbox API, bell, and Web Push opt-in are present. Inventory reorder alerts are the first producer. Broader types, delivery preferences, localization, and backend integration tests remain in the backlog.

## Domain boundary

Create a `notification` context owned by LolyPos. Xolo remains the identity provider; LolyPos uses its authenticated user ID and local store membership to decide who may receive and view notifications. A notification is delivered to a specific user, optionally for a specific store. The inventory context publishes a durable fact; the notification context chooses recipients, renders the message, stores deliveries, and later sends optional push.

Separate the originating event from the user-facing delivery:

| Model | Purpose | Core attributes |
| --- | --- | --- |
| `Notification` | One user-facing message produced from a business event. | `id`, `type`, `importance`, `title`, `description`, `created_at`, optional `store_id`, `source`, `metadata`, `destination`, `dedupe_key`, optional `expires_at` or `resolved_at` |
| `NotificationRecipient` | One user's independent delivery and attention state. | `notification_id`, `user_id`, `delivered_at`, optional `seen_at`, optional `read_at`, optional `push_sent_at` |
| `NotificationSource` | Stable link to the domain fact that caused the message. | `context`, `event_id`, `resource_type`, `resource_id` |
| `NotificationDestination` | Safe location in the app to inspect or resolve the item. | route name/type and typed IDs such as `store_id`, `product_id`, `variant_id`; optional action label |
| `NotificationSubscription` | Optional future Web Push device registration. | `user_id`, device identifier, endpoint, keys, enabled store/type preferences, `created_at`, `last_used_at` |

`title` and `description` are required, human-readable content. `metadata` is optional, versioned, small JSON for type-specific display data, such as quantity and reorder point; it must be validated by notification type and never contain credentials. `destination` is optional because some notices need no action. Store typed route data rather than an arbitrary external URL. Resolve and authorize the route when the user opens it; if the underlying item was deleted or access was revoked, show a safe unavailable state. Keep source IDs and dedupe keys internal to the API response unless the client needs them.

For localization, define a message template key and parameters alongside the rendered `title` and `description`, so the inbox can render Spanish or English without losing the message's original meaning. The first implementation may store localized text for the supported languages; the exact storage shape belongs in the implementation design.

## Types, importance, and icons

Use a stable type code and a controlled presentation registry. The server sends `type` and `importance`; the UI maps each type to its icon, label, and fallback. Do not accept arbitrary icon names from a producer or metadata.

| Initial type | Meaning | Suggested icon | Default importance | Destination |
| --- | --- | --- | --- | --- |
| `inventory.reorder_point_reached` | Stock reached or fell below its reorder point. | `mdi-package-down` | `warning` | Product inventory for a shared pool, variant detail for per-variant stock |
| `inventory.out_of_stock` | Optional later escalation when stock reaches zero. | `mdi-package-variant-remove` | `critical` | Matching inventory location |
| `system.announcement` | General operational notice. | `mdi-information-outline` | `info` | Optional |
| Unknown future type | Safe fallback while older clients are running. | `mdi-bell-outline` | supplied importance or `info` | Optional |

Importance is an enum independent of type: `info`, `warning`, `critical`. Use it for order, color, accessible text, and push policy; icon shape and label must still carry meaning without color. Avoid using `critical` for an ordinary threshold alert. Keep the type catalog extensible without adding a new field to the core model for every feature.

## State rules and invariants

- `seen_at` means the notification was present when the user opened the inbox. `read_at` means the user deliberately opened it or used **Mark all as read**. Reading implies seen: set both timestamps if needed.
- State is per recipient. One manager reading an alert must not change another manager's state. `seen_at` and `read_at` are monotonic and idempotent; retries preserve the first timestamp.
- Bell badge = count of **unseen** notifications for the active store; the inbox can separately label unread entries. Opening the bell navigates to `/notifications`, loads the inbox, and marks all notifications that existed at entry as seen. The badge clears for that set. Newly arriving notices remain unseen.
- **Mark all as read** is an explicit action on the inbox. It sets both timestamps on all eligible notifications for the active store that existed when the action began. A notification opened individually is marked read before navigating to its destination.
- Authorization is checked for list, count, seen/read mutation, and destination. An active store member can only see deliveries addressed to them for that store. Define how store-wide or global announcements appear before adding those types.
- A producer uses a stable `dedupe_key` (for inventory, the alert episode ID plus recipient) so retries do not duplicate inbox entries or push. Resolution updates the source episode; it does not erase the notification or reset someone's read state.

## Bell and inbox interaction

1. Add an accessible `mdi-bell-outline` button to `AppBar.vue`, between the cart and menu actions. Show a capped unseen badge (`99+`) only when nonzero; tooltip and accessible label should say **Notificaciones** and include the count. Keep the current primary purple app bar and ensure the three icon targets fit on a narrow phone.
2. Bell click navigates directly to `/notifications`; it does not open a popover. Show a compact list with icon, importance label, title, short description, store, relative time, seen/unread indicator, and an optional **Ver inventario** or equivalent action. Group by recent/earlier if useful, and paginate older items. Include loading, empty, and error states.
3. On entry, fetch a server-generated cutoff/cursor with the list and call `mark all seen` with that cutoff. This marks all existing entries for the active store, including older pages, while preserving any notifications created after the user opened the page. Refresh counts after the mutation. Do not equate opening the page with reading every item.
4. Place **Marcar todas como leídas** at the top of the inbox, disabled when there are no unread items. Keep individual rows actionable. If there is no valid destination, opening a row still marks it read and shows its full details.
5. Handle store switching: refetch list and badge for the new active store. Never carry the old store's count into the new store. A later all-stores view can be considered separately.

## Proposed API contract

- `GET /notifications?store_id=&cursor=&limit=` returns recipient-scoped items, a pagination cursor, counts, and a server cutoff for bulk actions.
- `GET /notifications/counts?store_id=` returns `unseen` and `unread` counts for the bell and inbox.
- `POST /notifications/seen-all` with `store_id` and server cutoff marks all existing eligible items seen.
- `POST /notifications/read-all` with `store_id` and server cutoff marks all existing eligible items read and seen.
- `POST /notifications/{id}/read` marks one recipient delivery read and seen, then the UI follows an authorized destination.

These names are illustrative; route conventions should match the existing API. Bulk operations must be idempotent and scoped on the server by the authenticated user. Do not trust a `user_id` supplied by the browser.

## First delivery slice and review criteria

Implement the domain, persistence, recipient rules, and in-app inbox using `inventory.reorder_point_reached` first. Add push only after the in-app path works; push uses the same notification ID and never becomes the only record. Verify two recipients, two stores, stock event retries, threshold edits, store switching, incoming notifications during inbox entry, unknown type fallback, deleted destination, and mobile app-bar width. Review the bell and inbox wireframe before UI implementation.

## Repository evidence

`lolypos-ui/src/components/AppBar.vue` currently has logo, cart, and menu actions but no bell. There is no notification context or inbox. The existing [inventory notification proposal](inventory-reorder-notifications.md) details the reorder trigger, deduplication, and optional push phases.

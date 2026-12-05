# Sales history UI specification

Status: DRAFT design for `initiative-sales-history`, 2026-11-30. Review gate: `hitl = true`. Source: [sales architecture](arch-spine.md), [initiative requirements](initiative-sales-history.md), the existing `ProductCatalogSurface.vue` and `VariantCatalogSurface.vue`, owner dashboard grid, shared drawer, cart receipt flow, and notification inbox. This document specifies future UI; it does not indicate these pages or actions are built.

## Design intent and existing pattern

Productos and Variantes use a compact `primary-light` task header (`rounded-[20px]`, `p-4`, `text-lg`), hide the decorative icon and helper text on phones, give search its own full-width row, then show a labeled 48 px filter action. Results use `surface-light` cards with clear title, secondary metadata, and a visible status chip. The owner dashboard's **Módulos de gestión** is a two-column grid of linked cards; the drawer is the shared navigation shell. Sales should follow this hierarchy and palette, including `max-w-md` phone content and clear empty/loading/error states.

**Implementation boundary:** [SALES-01](epic-sales-read-access/tickets.toml) approves backend read authorization only. The list, detail, return/cancel UI, and notification routing below are DRAFT until the supporting API, accounting, and action stories are approved. Do not show a button that calls today's bare `/sales/{id}/void` as if it were the new audited cancellation flow.

## 1. Navigation and roles (initiative R2/R5, C2)

| Place | Label and destination | Visibility and behavior |
| --- | --- | --- |
| Owner dashboard **Módulos de gestión** | `[ASSUMPTION]` Card **Ventas**, icon `mdi-receipt-text-outline`, description “Consulta ventas y gestiona devoluciones.”, route `/sales`; place after **Catálogo** in `ownerExploreItems`. | Owner only, because `/owner/dashboard` is owner-only today. Use the existing two-column grid/card size; this is a navigation shortcut, not a separate sales data store. |
| Shared navigation drawer | `[ASSUMPTION]` **Ventas** after **Carrito**, same icon and `/sales` route. | Owner and manager. The current drawer uses `isOwner` versus `else`; add explicit manager/worker role handling so a manager gets Sales without gaining the owner dashboard link. |
| Shared navigation drawer, worker | `[ASSUMPTION]` **Mis ventas**, same route and icon. | The UI list defaults to the worker's current/open shift sales. With no open shift, keep the link but show a “Sin turno abierto” state with a route to **Turno actual**; do not include older shifts in the default list. An active worker may still read another same-store sale when opening its detail from an authorized notification. No return/cancel controls. |

Use shared `/sales` and `/sales/:sale_id` pages with authentication and server-scoped data, not owner-only `/owner/...` routes or `requiresOwner` metadata. A selected store is required for owner/manager search. A notification may navigate directly to sale detail when the recipient has current active membership in that sale's store; the detail request rechecks access on the server. A revoked membership or deleted sale opens the safe in-app notice detail instead. The UI role check hides unavailable actions but the API remains the authority.

## 2. Sales list (initiative R1/R5, C2/C7)

### Header and search

- Match Productos/Variantes: compact `primary-light` card, **Ventas** title, desktop helper “Consulta ventas, pagos y movimientos.”, phone-hidden decorative receipt icon and helper text. No large hero or extra spacer before search.
- Full-width search input below the title, visible label **Buscar cliente o producto**, placeholder “Nombre de cliente o producto”, clear action, and search icon. `[ASSUMPTION]` Suggestions appear in labeled **Clientes** and **Productos** groups; choosing one creates an applied `Cliente: …` or `Producto: …` chip. It sends an exact `customer_id` or `product_id` to the backend, as the architecture specifies. Free typing is not presented as a completed search. Changing store clears the selected ID and stale results.
- `[ASSUMPTION]` A compact owner/manager **Cajero** selector lives in **Más filtros**; workers do not see it because their UI list defaults to the current/open shift. This default is a presentation choice; active workers remain authorized by the backend to read any sale in their store. A direct folio lookup can be added later if the API supports it; do not treat a truncated card ID as a search index.

### Filters and results

- Show three labeled, wrapping 48 px filter chips below the search: **Estado: Todos**, **Fecha: 30 días** `[ASSUMPTION]` default, and **Pago: Todos**. Each opens a bottom sheet/full-screen phone dialog with a clear selected state, **Aplicar** and **Limpiar**. Status choices: **Todas**, **Completadas**, **Devueltas parcialmente**, **Devueltas**, **Canceladas**. Date choices: **Hoy**, **7 días**, **30 días**, and **Personalizado** with a store-local inclusive calendar display. Payment choices: **Todos**, **Efectivo**, **Tarjeta**, **Transferencia**, **Otro**.
- **Backend dependency:** the architecture's proposed list API includes client, product, date, status, and cashier filters but does **not** yet include `payment_method`. Add a store-scoped `payment_method` query filter and appropriate index/query test before implementing the Pago chip. Never filter only the loaded cursor page and call it a complete result.
- Filters combine with AND and survive list → detail → browser Back. A changed filter resets the cursor and list. Show loading skeletons, a “Sin ventas” state for an empty store/shift, “Sin coincidencias” for filtered emptiness with **Limpiar filtros**, an inline retry on request failure, and **Cargar más** when the server returns a cursor. Do not show a fake exact total if the API omits it.

### Exact sale-card fields

Each card is one focusable link to `/sales/:sale_id`, `surface-light`, `rounded-[24px]`, `p-4`, with this reading order. `[ASSUMPTION]` Phone lists use one column; wider layouts may use two columns while retaining the same field order.

| Order | Field | Display rule |
| --- | --- | --- |
| 1 | **Folio / ID** | `Folio {invoice_number}`; if absent, `Venta {sale_id}` with a copy control on detail. Visually truncate a long ID without removing the full accessible name. |
| 2 | **Status badge** | Text plus icon/tone: **Completada**, **Devuelta parcialmente**, **Devuelta**, **Cancelada**. A separate **Reembolso pendiente** chip appears when card/transfer money is not externally confirmed; sale status alone never says payment settled. |
| 3 | **Date and time** | Store-local `dd MMM yyyy · HH:mm`, with full date/time in the accessible label. Keep the original sale time, not the latest return time. |
| 4 | **Client** | `Cliente: {name}` or **Sin cliente**; use a safe snapshot/fallback if the client was deleted. |
| 5 | **Item count** | `{n} artículo(s)` from original sold quantities; if returns exist, add a concise `· {n} devuelto(s)` without changing original count. |
| 6 | **Payment method** | **Efectivo**, **Tarjeta**, **Transferencia**, or **Otro**; do not use color alone to distinguish them. |
| 7 | **Total** | Original total and currency in prominent type. If adjusted, add a labeled `Neto tras ajustes` amount below; do not overwrite the original total. |

At 320 px the first row is folio then a wrapping status badge; date/client occupy their own lines; item count and method wrap before the prominent total. No horizontal scrolling or clipped amounts. The entire card is the primary link; a nested copy/action button must stop navigation and have its own name.

## 3. Sale detail (initiative R2–R6, C1–C6)

### Read-only hierarchy

1. Compact header with back control, **Venta {folio}** or fallback ID, original store-local date/time, status chip, and store name. Browser Back restores the list's search, filters, scroll, and cursor; a direct notification entry uses **Volver a notificaciones** when no list history exists.
2. **Artículos** card: per line show product/variant snapshot name or SKU fallback, SKU, quantity bought, unit price, line subtotal, quantity already returned, quantity still returnable, and saleable/restock result for any adjustment. Never replace locked historical price with today's catalog price.
3. **Importes** card: subtotal, discount, tax, original total, amount paid, charged-to-credit amount if any, returned/canceled amount, remaining net amount. Label each value and currency. `[ASSUMPTION]` Separate gross and net rows remain visible after an adjustment rather than collapsing to a single changed total.
4. **Pago y reembolso** card: original method, amount/reference safe to display, cash paid back if any, card/transfer **Pendiente de confirmación** or **Confirmado** with time and recorded reference. A pending refund is not shown as paid. No card credentials or complete account numbers.
5. **Venta y turno** card: client (or **Sin cliente**), cashier, original shift ID/date, actor and processing shift for each later adjustment. **Historial** timeline lists every return/cancel event with reason, actor, time, quantities, stock decision, and settlement state. An unavailable deleted target gets a readable fallback.

### Common actions and safe dialogs

| Action | Availability | Dialog and safeguard |
| --- | --- | --- |
| **Ver recibo** → **Imprimir / Compartir** | All roles permitted to read this sale. | Open a receipt preview dialog with the exact authorized receipt and store/client data before sharing. **Imprimir** invokes the browser print flow; **Compartir** requires an explicit shareable artifact/OS share support `[ASSUMPTION]`. Never share a raw authenticated API URL or silently send customer data. If unavailable, explain why and keep **Imprimir**. Closing preview makes no sale change. |
| **Devolver artículos** | Owner/manager only, when server says return is eligible. | Full-screen phone flow: select one or more line quantities `0…remaining`; require a reason; require an explicit **Apto para volver al inventario** toggle per selected line (off means no restock). Show refund amount, method, affected shift, and **Efectivo: reembolso inmediato** or **Tarjeta/Transferencia: pendiente de confirmación**. Final review repeats each line, quantity, saleable choice, refund, and pending/complete state. Submit button **Confirmar devolución** remains disabled until valid. No automatic selection of all items. |
| **Cancelar venta completa** | Owner/manager only, if server confirms original shift open, before handoff, completed sale, and no prior return. Put under a labeled **Más** menu to distinguish it from back/close. | Warning-tone dialog with folio, full amount, all items, `[ASSUMPTION]` required cancellation reason, stock reversal and refund state. Explicit final label **Cancelar venta completa**; secondary **Conservar venta**. It cannot submit from a stale client-side check: the server revalidates and shows its rejection without changing the page's historical data. Never offer this action after handoff, shift close, or partial return. |

Both adjustment dialogs use one in-flight submission, disable duplicate taps, and show a durable result/pending state before closing. A request timeout triggers a status refresh by operation ID before another submission; do not encourage a second refund. Dialogs trap focus, support Esc/back without losing an unsent form silently, restore focus to the opener, and keep the final action above the phone safe area and keyboard. `[ASSUMPTION]` A discard-changes prompt appears only after a reason, quantity, or saleable choice has been edited.

**Backend gating:** Handoff proof, partial-return amount allocation, and `OTHER` refund handling are still `[ASSUMPTION]` decisions in the architecture. Do not render enabled adjustment actions until server eligibility, quote, and settlement endpoints exist. Receipt sharing may require a separate export artifact; this design does not claim it exists today.

## 4. Responsive and human verification (`hitl = true`)

The existing catalog controls use 48 px high labeled actions; retain that touch target here. W3C's [reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow) calls for usable content at 320 CSS px, and its [target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum) sets a smaller accessibility floor. The 48 px design target follows this app's catalog pattern.

| Viewport | Layout contract | Human check |
| --- | --- | --- |
| **320 px** | One sale-card column; title, search, chips, and all seven fields wrap without horizontal page scroll. Filter sheet and return flow use the full width; footer and submit remain visible above safe area/keyboard. | Long folio, long client/product names, large MXN amount, all status and pending chips, custom date picker, and 2+ returned lines. |
| **360 px** | Same content order with more breathing room; three filter chips may wrap to a second row, never shrink below their readable labels/targets. | Search suggestions, keyboard covering input, menu overlay above content, receipt preview, and cancel warning copy. |
| **390 px** | One column on phone; cards may use a two-field metadata row only if every label remains legible. | Different payment methods, long reason, confirmation summary, and browser Back preserving list state. |

### Human checklist

- [ ] Owner dashboard card opens Sales for the active store; owner and manager drawer entries open it; worker sees **Mis ventas**, defaulted to current/open-shift sales. No unauthorized data appears during loading, store switch, logout, or access revocation.
- [ ] Search selects an exact client/product suggestion, clear/reset works, filters combine on the **server**, payment-method filtering covers all cursor pages, and Back restores search/chips/scroll. Empty, no-match, error, and next-page states are understandable.
- [ ] Every card shows folio/ID, original date/time, client, original item count, original total, payment method, and status badge at 320/360/390 px. Pending refund is separately labeled. No horizontal scroll, clipped currency, or color-only status.
- [ ] A direct sale URL or any notification already addressed to the recipient may open detail when that recipient has active membership in the sale's store, including a worker opening another worker's sale or a closed-shift sale. Existing `sale.completed` recipient eligibility remains owner/manager. Revoked/cross-store/missing sale opens safe notice detail or denial, without showing cached sale data. The worker list still defaults to current/open-shift sales.
- [ ] Receipt preview, print, and supported share path show exactly what will leave the device. Return requires selected quantities, reason, and explicit saleable toggle; cash versus card/transfer outcome is clear. Cancellation is offered only for a full eligible sale and has a distinct final confirmation.
- [ ] Double-tap, timeout, offline/retry, simultaneous adjustment on another device, and pending external refund never display a second successful refund or silently mark money moved. Returning from a dialog preserves read-only sale context.
- [ ] Keyboard-only and screen-reader review covers heading order, search label, chip selection, card link names, dialog focus/escape/return, error announcements, and 48 px actions. Check Android Chrome and iOS Safari/PWA at the three widths, including text enlargement and reduced motion.

Record device, browser, viewport, role, store/shift state, test sale, and any failed checklist item before the product owner marks a future UI story DONE. No source code or ticket status changes are part of this design document.

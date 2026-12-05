# UX-14 owner dashboard phone proposal

Status: APPROVED by the user on 2026-11-29 for UX-14 implementation. Source: the user's request to make the current compact mode default, retain its management grid, show summaries after it, and replace the mode toggle with a full-screen section settings dialog. See [architecture](arch-spine.md). `hitl = true`.

## Screen hierarchy

1. Small **Panel del administrador** header with a 48 px three-dot **Opciones del panel** button at the right. Its short menu contains the text action **Personalizar panel** with a settings icon. Close the menu before opening the dialog; return focus to the three-dot button when the dialog closes. Keep the active-store context immediately below so every metric has an obvious store. This matches the existing owner-page overflow-menu pattern and leaves the header uncluttered at 320 px. The trade-off is one extra tap for an infrequent action; the menu item text makes its purpose explicit.
2. **Módulos de gestión**: preserve the existing two-column grid and six destinations (Personal, Tiendas, Catálogo, Turnos, Clientes, Gastos). Preserve each icon and title; shorten descriptive copy only if phone review finds wrapping. A grid card should behave as a real link with a clear focus state.
3. Default information order: **Operación actual**, **Resumen financiero**, **Ritmo de ventas**, **Más vendidos**. Use the existing data and the clearer labels in the section review below. Avoid repeating the active store inside Operación actual.
4. Keep the existing fixed **Ir al modo escaneo** action reachable. Analytics loading must not make this navigation action unavailable.

```text
Panel del administrador                         [⋮]
                                       ⋮ → Personalizar panel
Tienda activa: Tiendita

Módulos de gestión
[Personal] [Tiendas]
[Catálogo] [Turnos]
[Clientes] [Gastos]

Operación actual
[Ingresos del turno] [Ventas del turno]
[Turno abierto · trabajador]

Resumen financiero
[Ventas registradas] [Ingresos acumulados]

Ritmo de ventas
[Última hora] [Últimas 24 h] [Últimos 7 días] [Últimos 30 días]
Más vendidos
[Producto · variante] [unidades · ingresos]

[Ir al modo escaneo]
```

## Full-screen customization dialog

- The header's three-dot button has accessible name **Opciones del panel**, an expanded state, and a 48 px touch target. The opened menu has one clearly labeled item, **Personalizar panel**; no unlabeled icon is expected to explain the feature by itself. Keep it inside the existing dashboard page header, not in the global app bar.
- Header: **Personalizar panel**, a short explanation, and an accessible **Cerrar sin guardar** control. The content scrolls inside the dialog. The bottom bar stays visible above the safe area with **Restablecer**, **Cancelar**, and primary **Guardar cambios**; on narrow screens, arrange controls without clipping.
- Show **Módulos de gestión** as a pinned, always-visible preview row with the explanation “Siempre visible para acceder a tus herramientas.” The active store and scan action are also fixed under the approved UX-14 direction.
- Each of the four information rows has a title, short description, a **Mostrar** switch, a visible grip handle, and a **Mover** button. Drag from the grip to reorder the rows; on a phone, use a short hold on the grip so ordinary vertical scrolling still works. Move the whole row, including hidden rows, so restoring a hidden section puts it where the owner left it. The **Mover** button opens **Subir** and **Bajar** actions for touch, keyboard, and assistive technology; disable only the unavailable direction. A subtle raised row and insertion line show the drop target, and a short announcement reports the new position. Dragging the switch or body text must not start a move. [W3C's dragging guidance](https://www.w3.org/WAI/WCAG22/Techniques/general/G219.html) calls for a single-pointer alternative; the move actions supply it.
- No sortable/drag package is currently installed in `lolypos-ui`. The later implementation must choose a touch-capable mechanism and check dialog scrolling and drop behavior on actual Android and iOS devices before treating drag as complete.
- Changes stay in a draft until **Guardar cambios** succeeds. **Cancelar**, Close, Escape, or browser Back discard the draft. **Restablecer** changes the draft to the proposed default; Save still confirms it. Show a short success message after save; keep the dialog and draft with a clear retry action if save fails.
- If all four information sections are hidden, the dashboard still shows the grid and a quiet “Agrega información a tu panel” prompt with a **Personalizar panel** action. Do not create empty cards.

## Screen states and accessibility

| State | Expected presentation |
| --- | --- |
| First visit or old profile | Grid first; all four information sections visible in default order. |
| Overflow menu open | One text action is visible; selecting it closes the menu and opens the full-screen dialog. |
| Dragging or moving a section | Show its target position and keep the dialog scrolled to the moved row; switches and Save remain reachable. |
| Loading one metric source | Show a skeleton only in that section; other sections and navigation work. |
| No active store or shift | Keep the grid; show a clear store/shift empty message instead of misleading zeroes. |
| One analytics source unavailable | Show its existing unavailable message only in that section. |
| Save in progress | Prevent double save, retain the draft, and announce progress. |
| Save fails | Keep prior dashboard layout active, show error in dialog, allow retry. |

- Move focus to the dialog title or first control on open, trap focus there, and restore it to **Opciones del panel** on close. Label move-menu actions with the section name, for example “Subir Resumen financiero”; announce the new position. Switches expose the section name and shown/hidden state. The order in the accessibility tree follows the visual order. The grip is an optional pointer shortcut; the **Mover** menu is operable with one tap and the keyboard.
- Preserve readable money, long worker/store names, 44 px or larger touch targets, and clear focus/contrast at 320, 360, and 390 px. Check large text, Android and iOS safe areas, on-screen keyboard, scrolling, and browser Back.
- The existing management cards currently use click handlers on `v-card`; a later build should make them semantic links or equivalent keyboard-operable controls without changing their grid look.

## Information-section review

The following is a presentation refinement using the current API data. It does not change totals, ranking, time windows, or destination routes.

| Section | Source finding | Proposed phone presentation |
| --- | --- | --- |
| **Operación actual** | `shiftStore.currentSummary` is for the current shift, while the card says “Ventas de hoy”; the active store is repeated in a fourth card, and the worker name is truncated. | Keep two compact numbers: **Ingresos del turno** and **Ventas del turno**. Put **Turno abierto** and the worker's full name in a full-width line below. If no shift is open, show **Sin turno abierto** and a clear route to Turnos rather than placeholder currency. Do not duplicate the store card. |
| **Resumen financiero** | `analyticsStore.summary.total_sales` is a count of completed sales; `total_earnings` sums completed-sale totals for the active store. The current “Ganancia acumulada” label can sound like profit after expenses, which this API does not calculate. | Use **Ventas registradas** for the count and **Ingresos acumulados** for money, with a short **Histórico de la tienda** caption. Give long amounts room to wrap or stack at 320 px; do not truncate them. |
| **Ritmo de ventas** | The API uses rolling windows of 1 hour, 24 hours, 7 days, and 30 days; the current “Hoy” and “Esta semana” labels suggest calendar periods. Four icon-heavy rows and helper sentences make the block tall. | Keep **Ritmo de ventas** as the section name and add **Ingresos recientes** as a short caption. Use four compact label/amount rows: **Última hora**, **Últimas 24 h**, **Últimos 7 días**, **Últimos 30 días**. At 320 px an amount may wrap below its label. |
| **Más vendidos** | The current analytics endpoint ranks variants by revenue, not distinct products by units. The card shows a variant name first and can truncate the product identity; rows use click-only `v-card` navigation. | Show **Variantes por ingresos · histórico de la tienda** under **Más vendidos**. Keep the current top five and sort order. Show product name, variant name, units, and revenue in each row; make the row a semantic link to variant analytics. If an ID cannot resolve, show readable non-link text. A true product-level ranking needs a separate data decision. |

The analytics store still has a mock-number fallback for a malformed summary or period response. A future dashboard build should show **No disponible** rather than unlabeled sample figures in an owner's live dashboard; a genuine zero from the API remains zero. [ASSUMPTION] Sample numbers are intended only for explicit demo mode.

## Human visual verification (`hitl = true`)

- On 320, 360, and 390 px phones, verify grid cards remain two columns without clipped labels, and the default information sections appear below them in the agreed order.
- Open the three-dot menu with touch and keyboard, then the dialog. Verify menu text, expanded state, focus return, header/footer reachability, safe area, long labels, and scroll while the keyboard is open.
- Reorder once by the grip on Android and iOS and once with the **Mover** menu using touch and keyboard. Verify no accidental reorder while scrolling or toggling visibility and that the announced order matches the visual order.
- Hide one section, reorder two sections, save, leave and return, then sign in on another device. The saved layout should return; the grid and scan action remain available.
- With realistic long money amounts and names, verify current-shift labels, store-lifetime labels, rolling period labels, and variant ranking are correct and readable without truncating key information.
- Try all sections hidden, Cancel/Back after editing, Restablecer before saving, a failed save, a missing active store, an unavailable analytics source, and a store switch.

## Decisions confirmed by approval

- On 2026-11-29, the user approved UX-14 for implementation. The management grid stays first and cannot be hidden or reordered; only the four information sections move.
- The layout belongs to the owner account across devices, not to an individual store. Metrics continue to follow the active store.

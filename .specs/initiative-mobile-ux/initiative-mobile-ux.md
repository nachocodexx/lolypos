# Mobile UX initiative

Status: APPROVED for review and migration; implementation already exists for most source observations. Source of record for the original detail: [mobile UX review backlog](../mobile-ux-backlog.md). The original file is retained as an archive, including its evidence table, visual direction, and review criteria.

## Requirements

- **R1** (source: UX-01–06): Product creation is staged, usable at narrow widths, and operable with an on-screen keyboard.
- **R2** (source: UX-07–09, UX-11–13): Core navigation, catalog discovery, scanning, settings, and profile access are understandable and accessible on phones.
- **R3** (source: UX-10, UX-16): Variant editing and management remain reachable with the keyboard and present inventory tasks clearly.
- **R4** (source: UX-15, UX-17–22): Checkout and adjacent customer, staff, shift, and reporting flows use reachable, semantic controls.
- **R5** (source: UX-14 and user's 2026-11-28 dashboard request): Dashboard priorities and destinations are readable at phone widths. Review the current compact management grid as the default, then the operation and financial summaries and other information sections; review a full-screen section visibility/order dialog before approving implementation.

## Constraints

- **C1** (source: backlog visual direction): Preserve the existing purple identity, with green for confirmed success and red for errors, until token roles are separately approved.
- **C2** (source: backlog review criteria): Verify relevant layouts at 320, 360, and 390 px, including keyboard and pointer targets; a code change alone does not close a device-review item.
- **C3** (source: user confirmation in backlog): The existing payment select works. Its choice of control is settled; no four-button replacement is planned.
- **C4** (source: AGENTS.md): Only the user marks a built story DONE.

## Boundaries

This migration does not authorize a new navigation paradigm, token recoloring, or changes to the working payment selector. A bottom navigation and broader visual-system work remain alternatives requiring a separate decision. The original backlog remains a detailed source reference, not a second active board.

## Done when

Each mapped UX item has a traceable story and evidence. Required phone/browser reviews are recorded with `hitl = true`, findings are resolved or explicitly accepted, and the user marks the relevant stories DONE. [ASSUMPTION] UX items with current code but no explicit sign-off remain BUILT rather than DONE.

## Planning gate

The [catalog access architecture spine](arch-spine.md) records the UX-07–09 read-only comparison and implementation contract. Its shared-shell finding needs Product Owner reconciliation before UX-07 development. The [checkout stock-refresh architecture review](epic-checkout-operations/arch-spine.md) records a proposed response to the user's UX-18 verification finding; it does not change the current ticket or approve source edits. Broader cross-screen redesign still needs a separate architecture review; existing BUILT changes can be reviewed against their current stories.

## Epics and stories

Statuses and HITL flags follow the master backlog and the matching epic boards.

### Product creation on phones

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| UX-01 | Staged product creation | Guides product creation through saved stages that advance after successful requests. | DONE | No |
| UX-02 | One variant form at a time | Shows one variant form at a time with clear ways to add another or finish. | DONE | No |
| UX-03 | Numeric size input | Uses a phone-friendly numeric size field with positive-value validation. | DONE | Yes |
| UX-04 | Compact SKU field | Keeps the generated SKU visible in a compact field without repeated hints. | DONE | No |
| UX-05 | Narrow variant field layout | Keeps SKU, UPC, cost, and price fields readable on narrow phones. | DONE | Yes |
| UX-06 | Product footer with keyboard | Keeps product-form fields and footer actions reachable while the phone keyboard is open. | DONE | Yes |

### Catalog access and navigation

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| UX-07 | Owner catalog access in shared navigation | Adds an owner-only Catalog link to the shared drawer so all catalog pages are easy to reach. | DONE | Yes |
| UX-08 | Compact task headers | Gives Brands and Categories the same compact header layout as Products and Variants. | DONE | Yes |
| UX-09 | Full-width search and labeled catalog controls | Gives Brands and Categories full-width search, a labeled main action, and CSV actions under More. | DONE | Yes |
| UX-11 | Scanner failure states | Lets a cashier enter a UPC manually when camera scanning is unavailable. | DONE | Yes |
| UX-12 | Readable font settings | Keeps text readable at the small and large font settings on a phone. | DONE | Yes |
| UX-13 | Semantic profile access | Makes the profile control usable with a keyboard and screen reader. | DONE | Yes |

### Variant management on phones

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| UX-10 | Variant details editor with keyboard | Keeps the variant editor and its save, cancel, and scan actions reachable above phone keyboards. | DONE | Yes |
| UX-16 | Variant management hierarchy | Organizes variant inventory, editing, analytics, status, and shared-stock links for phone use. | DONE | Yes |

### Checkout and adjacent operations

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| UX-15 | Verify working payment selector | Checks that all four payment methods select correctly and show the right payment fields. | DONE | Yes |
| UX-17 | Checkout button as action | Makes the checkout action visible and prevents duplicate taps while payment opens. | DONE | Yes |
| UX-18 | Cart touch targets and stock-disabled + | Keeps cart controls easy to tap and disables plus when displayed stock is exhausted. | DONE | Yes |
| UX-23 | Refresh cart stock on entry and request | Refreshes cart stock when the cart opens or the cashier taps Actualizar existencias. | DONE | Yes |
| UX-19 | Customer search choices | Makes customer search results readable and selectable on a phone or keyboard. | DONE | Yes |
| UX-20 | Customer and expense dialog flow | Keeps customer and expense dialogs easy to close while preserving the previous context. | DONE | Yes |
| UX-21 | Staff form at phone width | Fits the staff creation form, validation, and keyboard into narrow phone screens. | DONE | Yes |
| UX-22 | Shift and report metrics | Shows the owner's chosen number of top-selling products in shift reports with links to product analytics. | DONE | Yes |

### Dashboard phone review

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| UX-14 | Customizable owner dashboard | Shows a compact dashboard by default and lets owners reorder or hide sections in a full-screen editor. | DONE | Yes |

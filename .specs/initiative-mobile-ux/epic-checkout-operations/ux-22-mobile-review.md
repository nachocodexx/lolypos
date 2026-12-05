# UX-22 — Shift and report metrics, mobile design review

Status: REVIEW PROPOSAL on 2026-11-27. UX-22 remains BUILT; `hitl = true`. This is a source-level audit and device review contract, not a phone/browser test or authorization to change application code.

## Scope and sources

- Story: [UX-22](tickets.toml), epic requirement R2 and constraint C2, archived [mobile UX backlog](../../mobile-ux-backlog.md).
- Screens: `lolypos-ui/src/pages/shifts/open.vue`, `src/pages/owner/shifts/index.vue`, `src/pages/owner/shifts/reports.vue`, and the review step in `src/pages/shoppingcart.vue`.
- [ASSUMPTION] The immediate review goal is to decide whether the current metric layouts are readable with realistic amounts and dates. A broader visual redesign remains outside UX-22.

## What the code already does

- The open-shift summary uses two metric columns on phones. Status and cash groups use two columns at phone width and three at the `sm` breakpoint. The owner shift page uses the same two-to-three pattern in its header metrics.
- The full report uses paired cards for opening/closing dates, cash, and sales, plus a two-to-three column reconciliation group. The sale review makes the total prominent and uses two-column payment and customer debt groups on phones.
- Most small metric labels use `text-xs` (12 px under the project's default scale); several amounts use `text-sm` or `text-base`. The report's opening and closing date values themselves still use `text-xs`.
- Loading skeletons and an empty-report state exist. The full report contains touch tooltips around several metric cards, but their activators are plain `div` elements; keyboard access and tap behavior need a real interaction check.

## Readability risks to verify

1. **Long values:** At 320 px, two cards inside a padded parent leave little width for a six-digit amount, currency formatting, or a date/time. The source does not prove that the result is legible on a device.
2. **Priority:** The open-shift summary gives all four metrics equal-sized cards. The report shows many sections before and after the core sales/cash numbers. Check whether a person can find **Ventas**, **Cobrado**, and **Diferencia** quickly.
3. **Report header:** Its 56 px icon, title, role chip, help button, back button, refresh button, and description share a narrow top area. This may push the first data card below the fold or make the title wrap.
4. **Meaning of details:** Tooltip-only explanations for report figures may be difficult to discover by touch or keyboard. Check that a user can understand each amount without relying on hover.
5. **Dense data states:** A report with no sales, many sales, a void, a large amount, a long cashier name, and a nonzero cash difference should all be reviewed. The proposed API seed initiative provides this data without waiting for a full shift.

## Recommended local contract if the review finds a problem

- Keep **Ventas** or **Ingresos** and the cash difference visually first in their relevant sections. Give a long primary amount one full-width row at 320 px; retain two columns for short secondary values when they fit.
- Present date and time on separate readable lines inside a card when the combined timestamp is cramped. Use at least a readable body size for values and prevent horizontal overflow.
- Keep the report header compact on phones: title and essential back action first, then helpful context on its own line. Keep refresh and help discoverable as labeled or accessible 44 px actions.
- Replace inaccessible tooltip-only explanations with a focusable/tappable information control or concise inline help. Keep the current metrics, calculations, routes, and purple palette.
- Do not change any layout until the device review records an actual clipping, scanning, or interaction problem. A local fix should be separately approved under UX-22; a cross-screen style initiative is a later decision.

## Screen states and interaction contract

| State | Review expectation |
| --- | --- |
| Empty | `Sin reportes de cierre` is clear and does not imply data is still loading. |
| Loading | Skeletons do not jump over fixed controls or leave the page apparently blank. |
| Populated/open | Open-shift summary and owner list show amount, currency, status, and labels without overlap. |
| Populated/closed | Report date/time, sales, cash reconciliation, and detailed lists remain scannable with large values. |
| Error | A failed refresh/read has a visible recovery path; note any missing feedback as a finding rather than inferring success. |
| Disabled/limit | Closing or other guarded actions retain their existing rules; the review does not redefine shift timing or stock policy. |
| Success | The just-closed report is reachable from the owner shift list after refresh. |

## Visual verification checklist — HITL

- [ ] On a 320 px phone, inspect open shift, owner shift list, full report, and cart sale review with the generated demo data. Record every clipped or ambiguous amount/date/label.
- [ ] Repeat at 360 and 390 px, and at desktop width; check whether the same number is easy to scan in each layout.
- [ ] Review zero-sales and high-sales reports, large currency values, a voided sale, and a nonzero cash difference.
- [ ] Tap and keyboard-focus the report help/tooltips, report selector, Back, and Refresh. Check readable names and 44 px targets.
- [ ] Confirm loading, empty, and failed refresh states are understandable; preserve the selected report when refreshing.
- [ ] Verify that a closed shift appears in reports without waiting until its scheduled end; record any report-generation failure separately.
- [ ] Decide whether UX-22 can be marked DONE as built, or provide exact screen/width/value examples for a focused fix.

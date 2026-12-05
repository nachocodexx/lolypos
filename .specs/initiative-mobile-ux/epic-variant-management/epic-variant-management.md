# Variant management on phones

Status: DONE by explicit user sign-off on UX-10 and UX-16. Source: [UX-10 and UX-16](../../mobile-ux-backlog.md).

## Requirements
- **R1** (initiative R3, UX-10): Details editing keeps fields and Save/Cancel reachable with a mobile keyboard; UPC scan returns to the draft.
- **R2** (initiative R3, UX-16): Variant summary, inventory action, editing, analytics, and activation have clear destinations and hierarchy.
## Constraints
- **C1** (initiative C2): Review iOS/Android keyboard behavior and shared-inventory routing on device.
- **C2** (source UX-16): Preserve per-variant versus shared-inventory distinctions.
## Boundaries
- This epic does not redefine stock accounting or add a second inline inventory editor.
## Done when
- Variant edit and management flows are reviewed end to end and user marks stories DONE.

## UX-10 closure

- On 2026-11-26, the user explicitly marked UX-10 DONE. The full-height editor exists in code, but separate iOS/Android keyboard, Save/Cancel, and UPC-scan device evidence was not recorded with this sign-off.

## Retrospective

- On 2026-11-26, the user explicitly marked UX-16 DONE. Both stories are now DONE, so this epic is closed. The variant detail screen presents summary and inventory information, an edit menu, analytics and activation controls, one cart footer action, and a route to dedicated inventory management. Shared inventory links back to product inventory. These are code observations; separate phone-flow evidence was not recorded with sign-off.
- The initiative's catalog `arch-spine.md` is scoped to UX-07–09 and does not define a UX-10/16 screen contract. The archived UX-16 backlog is the specific layout reference. Current code follows its separation of inventory tasks from variant details; no stock-accounting change was part of this epic.
- Preserve the user-accepted device-evidence gap in the story review notes. No application source or deployment behavior changed during closure.

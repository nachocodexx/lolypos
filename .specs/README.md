# BMad project specs

The [master board](backlog/tickets.toml) indexes initiatives, epics, and stories. `BUILT` means an implementation or artifact exists but awaits verification and user sign-off; only the user marks a story `DONE`. `APPROVED` is actionable work carried from an existing proposal; `DRAFT` still needs a decision. Epic boards contain local `R1`/`C1` links, dependencies, `hitl` checks, and acceptance criteria. See [deferred work](backlog/deferred-work.md) for decisions outside the current slices.

| Initiative | Epic boards | Original source archive |
| --- | --- | --- |
| [Mobile UX](initiative-mobile-ux/initiative-mobile-ux.md) | Product creation, catalog access, variant management, checkout operations, dashboard | [Mobile UX review backlog](mobile-ux-backlog.md) |
| [Notifications platform](initiative-notifications-platform/initiative-notifications-platform.md) | Core notifications → inventory reorder alerts | [Notification domain and bell](notifications-domain.md), [inventory reorder notifications](inventory-reorder-notifications.md) |
| [Bilingual domain docs](initiative-bilingual-docs/initiative-bilingual-docs.md) | Domain reference → publication | [Bilingual domain docs proposal](bilingual-domain-docs.md) |

The four original files remain unchanged in substance as source references. Their historical implementation observations and detailed design notes should be checked against current code before a story build. The [project context](project-context.md) records repository architecture, runbook, and test gates. Architect-owned `arch-spine.md` files are still pending for future redesign or contract changes.

The approved [demo-data initiative](initiative-demo-data/initiative-demo-data.md) is on the master board. [DEMO-01](initiative-demo-data/epic-shift-demo-fixture/tickets.toml) is BUILT for an existing demo store; DEMO-02 remains DRAFT for automatic two-store setup. Its [architecture spine](initiative-demo-data/arch-spine.md) and the [UX-22 mobile review](initiative-mobile-ux/epic-checkout-operations/ux-22-mobile-review.md) describe the data and phone checks.

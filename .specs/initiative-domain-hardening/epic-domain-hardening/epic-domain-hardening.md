# Domain authorization hardening

Status: DONE. Source: [initiative R1–R4 and C1–C3](../initiative-domain-hardening.md) and the user-confirmed rules in [domain-rules.md](../../domain-rules.md). Stories are listed in [tickets.toml](tickets.toml); HARDEN-01 through HARDEN-04 are DONE.

## Requirements

- **R1** (initiative R1; AUTH-03, AUTH-05, AUTH-06): Enforce the profile's single global role for store assignment and permissions. Only owners create stores, staff accounts, and global role changes. Managers retain only assignment and activation/deactivation of existing users.
- **R2** (initiative R2; STORE-03): Block operational writes for inactive stores. Hide them from managers/workers and allow owners read-only access.
- **R3** (initiative R3; POS-07): Sale creation must bind the requested store and authenticated caller to the open shift before any durable write.
- **R4** (initiative R4; POS-09): Protect all three existing sale read routes with current membership in the server-loaded sale or shift store.

## Constraints

- **C1** (initiative C1): The server uses `UserProfile.role`, current store assignment, and `StoreStatus`; a caller-supplied store/shift ID cannot grant rights.
- **C2** (initiative C2): Fail a mismatched sale before sale, payment, and inventory writes.
- **C3** (initiative C3): Keep authorized routes and payloads compatible and disclose no protected data on rejection.

## Boundaries

- Four focused backend stories only. No UI redesign, notification preferences or production, sale-history search, returns, or cancellations. The current/open-shift worker list default and authorized notification detail navigation are documented interface contracts.
- POS-09 governs backend access: any active worker assigned to the sale's store may read its sales. The UI defaults the worker's sales list to the current/open shift, while a notification link supplies navigation context only and sale detail performs fresh authorization without requiring an active shift. `HARDEN-04` was reviewed and APPROVED on 2026-12-03.

## Done when

- HTTP/domain tests prove global-role consistency; owner-only store creation and role changes; inactive-store read/write policy; sale actor/store/shift binding; and store authorization on all sale read routes. Existing authorized flows remain compatible. Each story reaches BUILT with test evidence and becomes DONE only after user review.

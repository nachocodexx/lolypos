# Domain authorization hardening

Status: DRAFT backlog initiative. Source: the user-confirmed rules in [domain-rules.md](../domain-rules.md), recorded 2026-12-01. This planning wrapper groups four requested backend stories; it does not change application behavior.

## Requirements

- **R1** (AUTH-03, AUTH-05, AUTH-06): Use `UserProfile.role` as the one global role across stores and routes. Only a global owner creates stores, provisions staff, or changes a global role. Managers may assign existing users and activate or deactivate store access without changing roles.
- **R2** (STORE-03): Inactive stores block operational writes; only a global owner retains read-only access, while managers and workers cannot access them.
- **R3** (POS-07): A sale uses a shift from the requested store opened by the authenticated caller.
- **R4** (POS-09): Sale detail, shift-sale list, and receipt reads require current active membership in the sale's store. Any active worker assigned to that store may read its sales; the sales UI defaults the worker's list to the current/open shift, while a fresh authorized notification link may open any sale in that store.

## Constraints

- **C1** (AUTH-03, STORE-03, POS-09): Resolve global role, store status, and membership on the server for each request. Client-selected store IDs and stored per-store roles are not authority.
- **C2** (POS-07): Reject a mismatched shift before writing a sale, payment, or inventory event.
- **C3** (existing API contracts): Keep authorized sale and store response shapes and route paths compatible; rejected requests disclose no protected data.

## Boundaries

- This initiative covers four backend hardening stories in [epic-domain-hardening](epic-domain-hardening/epic-domain-hardening.md). Planning adds no application code, notification settings, or sales-history features.
- The prior worker-read scope conflict is resolved: backend authorization follows POS-09 and grants active store members access to that store's sales. UI list defaults remain narrower for workers (current/open shift), and authorized notification links may open same-store sale detail after fresh server authorization. `HARDEN-04` was reviewed and APPROVED on 2026-12-03; its build plan is recorded separately.

## Done when

- `HARDEN-01` through `HARDEN-04` are individually approved, built, verified against R1–R4/C1–C3, and marked DONE by the user. The resolved POS-09 policy is reflected in `SALES-01` and `HARDEN-04` before either is built.

## Epics and stories

| ID | Title | Plain-English summary | Status | Manual check (HITL) |
| --- | --- | --- | --- | --- |
| epic-domain-hardening | Domain authorization hardening | Closes confirmed backend permission and sale-binding gaps. | DONE | No |
| HARDEN-01 | Global roles and staff authority | Makes the profile role authoritative and reserves store creation and global staff roles for owners. Managers retain scoped membership management. | DONE | No |
| HARDEN-02 | Inactive-store access | Stops operational writes to inactive stores, keeps them read-only for global owners, and denies manager/worker access while preserving authorized owner reactivation. | DONE | No |
| HARDEN-03 | Sale shift binding | Allows a sale only on the caller's open shift in the requested store, before any sale-related writes. | DONE | No |
| HARDEN-04 | Sale read access | Checks current membership for sale, receipt, and shift-sale reads; workers keep the current/open-shift list default, while notification navigation rechecks the requested sale. | DONE | No |

# UX-21 — Staff create dialog at phone width

Status: BUILT on 2026-11-27. User requested implementation of the [focused design proposal](ux-21-staff-create-dialog-proposal.md). Track: One Session, one dialog. Device and keyboard review remain `hitl = true`.

## Scope and decision

- Target only **Agregar integrante** in `lolypos-ui/src/pages/owner/staff.vue`. Keep **Editar acceso**, the shared `AppDialogShell`, staff routes, roles, and create API payload unchanged.
- On phones, use a full-height Vuetify dialog with a compact icon/title header, full-width scrollable fields, and a keyboard-aware fixed footer. At wider widths, keep a centered compact dialog with the same hierarchy.
- Add field-level required, email, and password-confirmation feedback; focus the first invalid field. Keep tour target IDs and successful create/tour progression.
- [ASSUMPTION] Cancel, close, and system Back discard the draft as the current dialog does. The proposal's dirty-draft confirmation is an open design choice and is not part of this build.

## Files and interface

- `lolypos-ui/src/pages/owner/staff.vue`: local create dialog template and state/handlers only. No new component API or backend request shape.
- `.specs/backlog/tickets.toml`, `epic-checkout-operations/tickets.toml`, `epic-checkout-operations.md`, this plan, and the UX-21 proposal: record build state and the chosen scope.

## Verification

1. Run `pnpm run type-check`, `pnpm exec vitest run`, and `pnpm run build-only` in `lolypos-ui`.
2. Inspect the final template for full-width fields, inline errors, keyboard/viewport event cleanup, accessible title and close control, loading guard, preserved tour anchors, and unchanged create payload.
3. Leave actual Android/iOS and 320/360/390 px visual checks for user review, including keyboard focus on the last field and opening the staff tour.

## Walkthrough and results

- `src/pages/owner/staff.vue`: **Agregar integrante** now has its purpose icon beside the title in a compact header. The form spans the available width and scrolls separately from the header/footer. At phone widths it fills the visible viewport; desktop retains a centered dialog. The footer uses a short **Guardar** label on phones and **Guardar integrante** on wider screens.
- Empty, invalid email, and mismatched-password submissions show field-level messages and focus the first invalid input. The form uses email keyboard/autocomplete hints, accepts keyboard submission, and disables dismissal or duplicate submission while saving. The existing staff creation payload, success flow, edit dialog, and onboarding tour IDs remain.
- [ASSUMPTION] Cancel, close, and system Back still discard the draft immediately, matching existing behavior. Dirty-draft confirmation remains a design choice for later review; it was not implemented.
- `pnpm exec vitest run`: 175 tests across 16 files passed (exit 0). Happy-dom emitted its existing AbortError messages during teardown.
- `pnpm run type-check`: passed, with the existing Volar rootDir notice. `pnpm run build-only`: passed, with Browserslist age and plugin timing notices.
- Targeted ESLint reported 12 existing findings in the staff page outside the new create-dialog block (blank-line formatting in surrounding markup and a prior tour watcher). The new dialog block has no remaining lint findings.
- Remaining HITL: review at 320, 360, and 390 px on Android and iOS; open the keyboard at the last field and verify footer/focus; submit invalid and valid forms; check Cancel/Back and the staff tour. Only the user marks UX-21 DONE.

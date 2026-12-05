# UX-21 — Agregar integrante dialog, mobile design proposal

Status: Built for review on 2026-11-27 after the user's implementation request; `UX-21` remains BUILT pending device review and user sign-off. `hitl = true`. See the [build plan](story-ux-21-plan.md) for the implemented scope and checks.

## Scope and current finding

[ASSUMPTION] “This dialog” means **Agregar integrante** on `src/pages/owner/staff.vue`, opened from the staff page. The **Editar acceso** dialog, the surrounding staff page, and a cross-app visual initiative are outside this proposal.

The current create dialog uses `AppDialogShell` inside a 440 px modal. The shell places a 48 px icon in a left column and puts the title, description, **all form fields**, and actions in a right column. The icon clearly communicates “add a person,” but that layout takes width from every field on a 320–390 px phone. The form already stacks name and password fields on narrow screens and has autocomplete hints. Validation is currently a general app error; individual fields use `hide-details`, so the error is not beside the field. The email field has autocomplete but no explicit email input type.

## Recommended direction

Keep the existing `mdi-account-plus-outline` icon as a **40 px tinted badge in the header**, alongside **Agregar integrante**. Put the short purpose sentence on a full-width line under the title. The form starts below the header and uses the full available width. This preserves the recognizable icon without making it a permanent side rail for the form.

At phone widths, use a full-height dialog with a fixed header, one independently scrolling form, and a keyboard-aware action footer. At wider widths, present the same hierarchy in a centered card no wider than about 480 px. Reuse the current purple palette, Vuetify fields/buttons, and the existing `visualViewport`/safe-area approach used by the variant-details editor. Implement this locally for the create dialog; do not change `AppDialogShell` globally as part of UX-21.

```text
┌────────────────────────────────────┐
│ [person+]  Agregar integrante   [×] │
│ Crea un acceso para esta tienda.   │
├────────────────────────────────────┤
│ Datos de la persona                │
│ Nombre                             │
│ Apellido                           │
│ Correo electrónico                 │
│ Usuario                            │
│                                    │
│ Acceso                             │
│ Rol                                │
│ Contraseña                         │
│ Confirmar contraseña               │
│                                    │
│ (This area scrolls with keyboard)  │
├────────────────────────────────────┤
│ [ Cancelar ] [ Guardar integrante ] │
└────────────────────────────────────┘
```

## Interface contract

### Layout and hierarchy

- Header: 40 px icon badge, title, and a 44 px close target in one row. The icon is decorative because the adjacent title names the dialog. Keep the subtitle short and below the row so it never narrows the form.
- Body: a single 16 px padded column at 320, 360, and 390 px. Group the current fields as **Datos de la persona** and **Acceso**; use subtle text headings, not extra cards. Keep the existing field order and role choices. At desktop width, name/last name may share a row, but the mobile field order stays linear.
- Footer: **Cancelar** as secondary and **Guardar integrante** as primary, each at least 48 px high. The phone label is shortened to **Guardar** so two actions fit at 320 px. Keep the footer visible above the safe area and keyboard when feasible; the body scrolls independently and brings the focused field into view. The footer must not cover the final field or its validation text.
- Preserve `#tour-staff-form`, `#tour-staff-email`, `#tour-staff-username`, `#tour-staff-role`, and `#tour-create-staff-submit`, adjusting tour targeting/copy only if the layout requires it.

### States and behavior

- **Initial:** all fields empty, no error messages. The primary action is visible and validates on submit rather than remaining silently disabled.
- **Validation:** show a specific message below each missing or invalid field; mark that field invalid and move focus/scroll to the first error. A mismatched confirmation points to **Confirmar contraseña**. Use `type="email"` and `autocomplete="email"` for email, `autocomplete="username"` for username, and the existing new-password hints. Keep a general error area for server errors that cannot be assigned to a field.
- **Saving:** show loading on the primary action and prevent duplicate submissions. Keep the form and current values visible. Resolve whether close/cancel should wait for the request to finish before implementation; do not silently discard a request in progress.
- **Success:** close the dialog and show the new member through the existing staff-list behavior. Preserve current submit semantics and backend payload.
- **Dismissal:** close and Cancel discard the local draft after an explicit tap/back action. Restore focus to **Agregar integrante** after close. [ASSUMPTION] A dirty-draft confirmation may be useful for a seven-field form; the current build preserves immediate dismissal until the user chooses otherwise.

### Accessibility and mobile review

- Give the dialog an accessible name from its visible title; announce inline errors and connect them to their fields. The decorative icon should not be announced as a second action. Close has an accessible **Cerrar** label.
- Check 320, 360, and 390 px widths, plus desktop at 768 px or wider. Check both Android and iOS software keyboards, including focus on the final password field, scrolling, safe-area spacing, and footer reachability.
- Ensure no horizontal overflow, clipped long field labels, or hidden error messages; touch targets are at least 44 px and controls remain usable at increased text size.

## Why this local change

The app already uses a full-height, independently scrolling editor with a fixed action footer for the variant details flow. Applying that established pattern to this seven-field create form addresses the width and keyboard problem while keeping the recognizable icon. A global `AppDialogShell` redesign would affect many unrelated customer, expense, product, and staff dialogs, so it belongs to the later design initiative if this focused result is accepted.

## Visual verification checklist — HITL

- [ ] At 320, 360, and 390 px, the icon and title are clear, while every field uses the full form width and the screen does not scroll horizontally.
- [ ] On Android and iOS, focus each field with the keyboard open; the focused field, its error text, and the action footer remain reachable.
- [ ] Submit an empty form, an invalid email, and mismatched passwords; each error appears beside the correct field and the first error receives focus.
- [ ] Submit valid details; loading prevents a second tap, the dialog closes after success, and the new member appears in the list.
- [ ] Test Cancel, close, and system Back with empty and partially completed drafts; focus returns to the add button.
- [ ] Run the staff onboarding tour; all existing form and submit anchors still point to visible controls.
- [ ] At desktop width, the dialog remains compact and the icon/title hierarchy still reads clearly.

## Decisions left for later review

1. Should an edited draft prompt before Cancel/close? The current build preserves immediate discard.
2. Should the same header treatment later be applied to **Editar acceso**, or should that wait for the proposed broader design initiative?

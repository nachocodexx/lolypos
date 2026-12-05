# UX-14 — Customizable owner dashboard build plan

Status: BUILT on 2026-11-29; human device review and user DONE sign-off remain open. Source: [UX-14 ticket](tickets.toml), [architecture](arch-spine.md), and [UX design](ux-14-dashboard-design.md). `hitl = true`.

## Scope and target files

- Identity domain/document/API/auth DTOs in `lolypos/src/lolypos/contexts/identity/`, `lolypos/src/lolypos/shared/infrastructure/auth/dtos.py`, and `lolypos/src/lolypos/api/dtos.py`: add a backwards-compatible owner `exploration.dashboard_layout` list of stable section IDs and visibility flags. Validate patches and default older profiles.
- `lolypos-ui/src/features/owner/dashboardLayout.ts`: default layout, normalization, move helper, and visible-section projection.
- `lolypos-ui/src/pages/owner/dashboard.vue`: keep the compact management grid as default; render the four metric sections in saved order; replace mode switch with three-dot menu and full-screen editor; touch drag plus a button/menu reorder alternative; truthful labels and independent loading/empty/error states; scan navigation always available.
- `lolypos-ui/src/stores/auth.ts` and `src/pages/settings.vue`: preserve the new profile field during unrelated settings saves. Use the existing profile settings PATCH for dashboard-only saves without overwriting other settings.
- Focused Python and UI tests for default/legacy/invalid layout, order/visibility, persistence, and navigation behavior.

## Interface and data flow

1. Missing `dashboard_layout` defaults to `operation`, `finance`, `sales_pace`, `top_products`, all visible. Unknown or future IDs in a read are ignored; missing current IDs are appended. Writes reject duplicate/unknown IDs or non-boolean visibility.
2. The dashboard reads layout from the signed-in profile, edits a draft in a full-screen dialog, and PATCHes only `exploration.dashboard_layout`. Only a successful response changes the active layout; failure leaves the dialog open and the old dashboard intact.
3. The grid, active store, and scan route are fixed. The management and metric APIs keep their current store scope and calculations. The section order is actual DOM order for keyboard and screen-reader users.
4. Touch/mouse dragging starts from a grip, with move up/down controls as a single-tap and keyboard fallback. Cancel/Back discards edits; Reset edits only the draft until saved.

## Verification

- API/domain checks: old profile default, valid partial patch, invalid/duplicate/unknown section IDs, non-boolean visibility, and preference round-trip.
- UI helper checks: default, hidden section, reordering, invalid read normalization, all hidden.
- UI type-check, Vitest suite, and production build; API focused and domain/bootstrap pytest.
- Human review pending: 320/360/390 px, Android/iOS drag and scrolling, menu/dialog focus and keyboard, another-device persistence, no-store/empty/error states. Only user can mark UX-14 DONE.

## Boundaries

No metric formula, ranking, analytics endpoint, management route, global app shell, or unrelated compact-mode preference changes.

## Walkthrough and verification result

- `lolypos/src/lolypos/contexts/identity/domain/user_profile.py`, `infrastructure/documents.py`, `api/schemas.py`, `lolypos/src/lolypos/api/dtos.py`, and `shared/infrastructure/auth/dtos.py` add the profile layout field with safe old-document defaults. API PATCH rejects malformed, duplicate, and unknown section IDs or non-boolean visibility.
- `lolypos-ui/src/features/owner/dashboardLayout.ts` holds the four stable section IDs, default order, read normalization, and move function. `src/stores/auth.ts` PATCHes only the layout and updates cached profile settings after server success. `src/pages/settings.vue` preserves it on unrelated settings saves; `src/stores/settings.ts` removes the obsolete dashboard-only local compact toggle while leaving profile `appearance.compact_mode` alone.
- `lolypos-ui/src/pages/owner/dashboard.vue` keeps the existing six management routes in a semantic-link grid, followed by ordered visible information. The section labels now reflect the existing shift, lifetime, rolling-window, and variant-revenue data. The three-dot menu opens a full-screen draft editor with show/hide switches, grip drag, move menu, reset, cancel, save, error, and success states. The scan footer no longer waits for analytics requests.
- Focused tests: 10 API domain layout tests, 8 UI tests across the layout helper and auth login/save suite. API domain/bootstrap: 98 passed. Identity HTTP: 4 passed, 13 skipped because MongoDB integration fixtures were unavailable. Full UI Vitest: 184 passed (happy-dom printed nonfatal teardown AbortError messages). UI type-check, production build, and targeted ESLint passed.
- Pending HITL: on 320/360/390 px phones, check grid/card wrapping, dialog safe areas and scrolling, Android/iOS drag versus page scroll, **Mover** with touch and keyboard, menu/dialog focus and Back, save failure, all-hidden state, and persistence on another device. The user decides when UX-14 is DONE.

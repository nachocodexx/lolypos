# NOTIF-06 — Foreground notification arrival cues

Status: BUILT on 2026-11-30; human device review remains required (`hitl = true`). Source: [core epic ticket](tickets.toml) R5/C1–C3, [notifications architecture](../arch-spine.md), and [project context](../../project-context.md).

## Target files and interface

- `lolypos-ui/src/components/AppBar.vue`: change the existing unseen-count badge to red, keep the bell action, and cue once for a newly increased active-store count after an initial baseline. Refresh on focus, foreground visibility, and service-worker push messages; retain the existing 60-second poll. Use a brief animation that respects reduced motion and expose the count to screen readers.
- `lolypos-ui/src/stores/notifications.ts`: reject stale count responses after a store change or newer count request.
- `lolypos-ui/src/stores/settings.ts` and `lolypos-ui/src/pages/settings.vue`: add a device-local sound switch, enabled by default, and a labeled preview control separate from Web Push subscription.
- `lolypos-ui/src/composables/notificationArrival.ts`: keep the count-baseline/deduplication rule and the short, low-volume Web Audio chime in one small helper. Audio starts only after user interaction and fails quietly when unsupported.
- `lolypos-ui/public/push-sw.js`: ask already-open windows to refresh after a push; the service worker retains control of the background notification itself.

## Verification

- Unit checks for baseline, count increase/decrease, repeated count, scope reset, foreground suppression, and the device-local sound preference.
- Run the UI tests, type check, and build with pnpm.
- Human review: 320/360/390 px, desktop, Android/iOS, keyboard and screen reader labels, reduced motion, foreground arrival/dedupe, mute/preview, browser audio permission, store switch, and browser background push behavior. Record limits before user DONE sign-off.

## Boundaries

- Use the current store-scoped counts only; the future combined personal feed and badge belong to NOTIF-18/19.
- No change to notification server routes, recipient policy, push payload, or background OS sound.

## Build walkthrough and verification

- `AppBar.vue` now uses one red count badge (1–99+) and announces new counts through an accessible status element. It establishes a baseline on initial load or store switch, then animates and sounds once on a later foreground count increase. Focus refreshes silently so a notice received while the tab was hidden does not replay as a foreground arrival.
- `notifications.ts` marks a count baseline as loaded and rejects older count responses after a newer fetch, attention update, or store switch. This keeps the bell from jumping backward on delayed requests.
- `settings.ts` and `settings.vue` keep a default-on sound choice in this device's local storage and offer a labeled preview. The choice does not change profile settings or the push subscription.
- `notificationArrival.ts` holds the arrival rule and a 280 ms low-volume chime. Web Audio is unlocked after user interaction; unsupported or blocked audio leaves the visual cue intact.
- `push-sw.js` asks open windows to refresh counts after displaying the existing generic push notification. A duplicate push/count refresh does not replay a cue; the browser or operating system still controls background sound.
- Added focused arrival, stale-response, store-switch, and sound-preference tests. `pnpm exec vitest run`: 20 files, 189 tests passed. `pnpm run type-check` and `pnpm run build-only` passed. Targeted ESLint for the new helper, tests, and service worker passed. Existing lint findings remain in older UI files, including `AppBar.vue`, `settings.vue`, and `notifications.ts`.

## Human verification checklist

- [ ] Confirm badge count, bell click, and layout at 320, 360, and 390 px, plus desktop.
- [ ] Trigger a new active-store notice in an already-open foreground tab; observe one soft sound and one brief animation, and measure detection delay with push available and with polling only (up to 60 seconds plus request time by design).
- [ ] Check initial load, reload, store switch, repeated push, repeated poll, seen-all, and a hidden-tab return for unwanted replay.
- [ ] Turn device sound off and on; check the preview and browser audio permission behavior on desktop, Android, and iOS.
- [ ] Check keyboard and screen reader announcement, reduced-motion behavior, and background push controlled by the browser/OS.

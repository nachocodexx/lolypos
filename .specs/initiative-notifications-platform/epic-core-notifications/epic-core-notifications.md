# Core notifications

Status: DONE by explicit user sign-off on NOTIF-06, 2026-11-30. Source: [notification domain and bell proposal](../../notifications-domain.md). The inventory alert epic follows this core foundation.

## Requirements
- **R1** (initiative R1): Notification and recipient records preserve per-user attention state, typed source/destination, and dedupe.
- **R2** (initiative R2): Store-scoped API, bell, and inbox support counts, pagination, seen/read cutoffs, unknown types, and store switching.
- **R3** (initiative R4): Optional push subscription, service worker handling, and delivery are subordinate to the inbox.
- **R4** (initiative R5): Integration and device checks cover two recipients/stores, authorization, late arrivals, deleted destinations, and narrow app bar.
- **R5** (user request, 2026-11-29): Add a visible red cue and restrained foreground motion/sound when the active store receives a new notification.
## Constraints
- **C1** (initiative C1–C2): Xolo identity and recipient monotonicity/scoping remain unchanged.
- **C2** (initiative C4): Push is optional and uses minimal payloads.
- **C3** (notification domain attention model and browser behavior): Arrival cues must follow newly detected active-store notifications without replaying on initial load, store change, retries, or duplicate delivery. Respect reduced-motion and browser audio restrictions; let users mute app sound.
## Boundaries
- Additional notification types, per-type preferences, and localization are future decisions, not part of first-producer acceptance.
- App-controlled bell motion and sound apply while the app is open. The browser and operating system control the appearance and sound of background Web Push notifications.
- The bell uses one compact red count bubble (1–99+); the count remains in the accessible label. The user closed NOTIF-06 with this implementation.
- NOTIF-06 cues on detection. Service-worker messages and foreground focus can refresh sooner, while 60-second polling remains the fallback when push is off. A stricter near-immediate guarantee requires a separate transport decision; no live latency measurement was supplied with sign-off.
- New notification types, per-type settings, and the local test sender are planned in the separate [notification expansion epic](../epic-notification-expansion/epic-notification-expansion.md).

## NOTIF-06 UX review (2026-11-29)

- **Before:** The bell opens `/notifications` and shows an amber unseen count. The count refreshes on entry, store change, and a 60-second timer. There is no app-controlled arrival motion or sound.
- **Proposed:** Keep the bell action. Show one compact red count bubble while the active store has unseen notices; announce the count for screen readers. For a newly detected batch, move the bell once for 300–500 ms and play one short, soft chime in the foreground after the browser permits audio. Offer a labeled sound switch and preview in Settings; keep motion still when reduced motion is requested.
- **Arrival source to resolve:** A push service worker could ask an open window to refresh counts when push is enabled. Refresh on window focus and retain polling as a fallback. The arrival cue must use the refreshed active-store state and avoid replaying for the same batch.
- **Manual review:** Check narrow app bars, desktop and phone browsers, Android/iOS push behavior, keyboard and screen reader labels, reduced motion, mute, repeat delivery, store switch, and a page that has not yet received a user gesture.
## Done when
- Implemented flows pass integration and device checks, and user marks stories DONE.
- NOTIF-06 foreground cues pass its device, motion, sound, deduplication, and accessibility checks before user sign-off.

## Retrospective (2026-11-30)

- All five core stories, NOTIF-01–04 and NOTIF-06, are DONE in the master and local boards. The user explicitly marked NOTIF-06 DONE after its build. The notifications initiative stays open for inventory alerts and the notification expansion epic.
- The implementation follows R1–R5/C1–C3: the API keeps recipient-scoped seen/read state and store authorization; the bell shows the current store's red unseen count; a new foreground count triggers one 420 ms reduced-motion-aware animation and a short soft chime after browser-permitted interaction. Settings keeps a device-local mute and preview separate from Web Push. Push messages ask open windows to refresh; focus and the existing 60-second poll cover other cases. Stale count responses are rejected.
- Architecture difference and limit: count-based detection follows server counts rather than a real-time stream or notification ID. Push and focus improve refresh timing, but polling can still take up to 60 seconds plus request time. The combined personal/store inbox and corresponding cue remain planned in NOTIF-18/19. No server recipient or push payload contract changed in NOTIF-06.
- Verification on record: NOTIF-04 passed four Mongo-backed HTTP tests and 98 domain/bootstrap tests. NOTIF-06 passed 189 UI tests, type check, production build, and targeted new-file ESLint. The user's DONE sign-off did not include separate results for each desktop, Android, iOS, phone-width, keyboard, screen reader, reduced-motion, audio, or measured-latency checklist item; those evidence limits remain in the build plan.

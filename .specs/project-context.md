# Project context

Deep reconnaissance: 2026-11-26. This is an inventory of the current workspace, not an approval to change application behavior. Runtime and test claims below are based on inspected files; no service or test suite was run for this audit.

## Purpose and boundaries

LolyPos is a point of sale system for small businesses. The shared deployment joins a Python API, a Vue client, two MongoDB replica sets, Redis, and a versioned external Xolo identity service. The API handles catalog, inventory, shifts, sales, customers, expenses, analytics, and notifications. The UI is a Spanish-first PWA for store operations and owner administration.

Why build here: changes to checkout, stock, shifts, or identity cross UI, API, and persisted data. A future ticket should identify the affected flow and its tests before source edits. Preserve store-scoped authorization, sale/payment invariants, existing API routes and payloads unless a ticket explicitly changes them, and the separation between LolyPos business data and Xolo identity. [ASSUMPTION] Those are baseline compatibility constraints inferred from current code and documentation, not newly approved product requirements.

Out of scope for this audit: redesign, migration, deployment, credential changes, source edits, and claims of live device or integration verification.

## Repository map

| Path | Current role |
| --- | --- |
| `lolypos/` | FastAPI service in `src/lolypos/`; context-oriented domain, application, infrastructure, and API modules; Python tests in `tests/`. |
| `lolypos-ui/` | Vue 3, Vite, TypeScript, Vuetify, Pinia, file-based router, Tailwind, PWA and Android-related files; tests beside stores, features, and composables. Uses pnpm 11.5.2. |
| `docker-compose.yml`, `deploy.sh`, `deploy/` | Shared deployment, environment templates, setup script, domain-reference generator, clean monorepo snapshot script. |
| `.github/workflows/` | CI, image publication, and documentation publication. |
| `docs/`, `zensical.toml` | Publishable architecture, API, deployment, frontend, model, and bilingual domain documentation. `site/` is generated output. |
| `.specs/` | Review backlogs and proposals. `backlog/` and `brainstorms/` exist but contain no tickets or brainstorm files at audit time. |

The root, API, and UI directories each contain Git metadata in this workspace. `docs/deployment/repository-migration.md` describes a clean monorepo snapshot because the two component histories contained tracked deployment secrets; preserve that migration boundary when preparing a public repository. Do not copy secret values into specs.

## Runtime flow

### API

`lolypos/src/lolypos/server.py` constructs the FastAPI app. Its lifespan opens the Motor MongoDB connection, creates indexes, then starts the inventory processor, notification push and reconciliation loops, and shift auto-closer; shutdown cancels them and closes MongoDB. `lolypos/src/lolypos/api/v1/router.py` mounts identity, store, catalog, inventory, notification, shift, sale, promotion, analytics, customer, and expense routers under the default `/api/v1` prefix. Each context generally separates `domain/`, `application/`, `infrastructure/`, and `api/`.

MongoDB stores LolyPos data, including inventory events and alert episodes, notifications and recipient states, shifts, sales, and customer accounts. Authentication delegates to Xolo; local user profiles and store roles support LolyPos authorization. The API's background inventory and notification workers mean stock changes and alert delivery may be separated in time. See `docs/architecture/overview.md` and `docs/api/reference.md` for published flow and route details.

### UI

`lolypos-ui/src/main.ts` mounts `App.vue` after registering Vuetify, Pinia, i18n, Vue Router, and touch events. `src/router/index.ts` uses generated routes from `src/pages/` and layouts; `src/router/guards.ts` checks route metadata, refreshes expiring tokens, loads profile/role data, and gates owner pages. `src/composables/useLolyposApi.ts` sends requests to `/api/v1` using a same-origin base in production or `VITE_LOLYPOS_API_URL` in local development; it attaches the bearer token and temporal secret, handles timeouts and 401 refresh/retry. Pinia stores coordinate cart, catalog, shift, active store, auth, notifications, and other UI state.

`src/App.vue` hosts global error and confirmation UI plus the worker shift gate. The cart and checkout UI lives in `src/pages/shoppingcart.vue`. The Vite PWA configuration generates a service worker and imports `public/push-sw.js`; the notification store and page expose the in-app inbox and optional browser push.

## Run and deploy

- API local: from `lolypos/`, `poetry install`, then `poetry run uvicorn lolypos.server:app --reload --port 20000`. Python requirement is at least 3.11. Its environment loader and deployment settings are documented in `docs/deployment/configuration.md`.
- UI local: from `lolypos-ui/`, `pnpm install --frozen-lockfile`, then `pnpm dev` on port 3200. Node 22 and pnpm 11.5.2 are used in CI. Do not substitute npm for project commands.
- Stack: `./deploy/setup-env.sh` copies missing `deploy/env/*.env.example` templates; configure the ignored real environment files, then `./deploy.sh config --quiet` and `./deploy.sh`. The script validates required Xolo and LolyPos credentials before `deploy` or `up` and wraps the root Compose file.
- Compose builds the LolyPos API and UI images. Xolo API/UI use pinned external images. Separate Xolo and LolyPos MongoDB replica sets, Xolo Redis, named volumes, health checks, and two networks support startup. Default host ports are UI 8080, API 20000, Xolo API 10001, and Xolo admin UI 3002. `lolypos-ui/nginx.conf` serves the SPA and proxies `/api/` to `lolypos:20000`.
- API Dockerfile installs Poetry dependencies and runs Uvicorn; UI Dockerfile builds with pnpm and serves static files through Nginx. `publish.yml` gates on CI and publishes API/UI images to GHCR on `v*` tags or manual dispatch. `docs.yml` builds Zensical documentation and deploys GitHub Pages. Consult `docs/deployment/xolo-upgrade.md` before changing an existing Xolo deployment.

## Test architecture and gates

| Scope | How it works | Current gate |
| --- | --- | --- |
| API domain/use cases | `lolypos/tests/domain/` tests value objects and aggregates; `tests/use_cases/` uses in-memory repositories for application behavior. | CI runs `poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts=''`. |
| API HTTP/integration | Top-level `lolypos/tests/test_*.py` use `httpx.AsyncClient` and ASGI transport; `conftest.py` supplies owner, manager, worker, store, catalog, inventory and DB fixtures. `test_e2e.py` exercises store → catalog → inventory → shift → sale/promotion/invoice → close/void. | The full suite is not a CI release gate. Mongo tests require a reachable MongoDB and can skip when unavailable. `pyproject.toml` normally requests 80% coverage; CI overrides `addopts`. |
| UI | Vitest with `happy-dom` is configured in `vite.config.mts`; 16 test files cover stores, feature helpers, and composables, including cart, catalog, auth, shift, scanner, and API-client behavior. | CI runs `pnpm run type-check`, `pnpm exec vitest run`, and `pnpm run build-only`. |
| Stack/docs | Compose validates and builds the two local images. Domain reference generation has a drift check. | CI runs `./deploy.sh config --quiet`, `./deploy.sh build`, and `python3 deploy/generate-domain-reference.py --check`. Docs workflow also builds Zensical. |

Useful local checks: `cd lolypos && poetry run pytest tests/domain tests/test_env_bootstrap.py -o addopts=''`; `cd lolypos-ui && pnpm exec vitest run && pnpm type-check && pnpm build-only`. The broader API integration suite needs its database and fixture conditions satisfied. The UI unit environment does not replace a browser or phone keyboard review.

## Existing `.specs/` work

- `mobile-ux-backlog.md`: 22 numbered mobile observations. Most have code changes in the current workspace; UX-06 product-form footer and UX-10 variant-details editor await phone review, and UX-14 dashboard remains a phone-sized review. Changed flows still need device checks before closure. User review confirmed the existing payment selector can switch methods; no four-button replacement is planned.
- `inventory-reorder-notifications.md`: proposal with first implementation in the workspace. Alert episode reconciliation, inbox, optional Web Push, and sweep exist; backend integration and live browser/device review remain open.
- `notifications-domain.md`: reusable notification boundary, recipient state, inbox, bell, and optional push proposal. First implementation is present; broader types, preferences, localization, and backend integration tests remain open.
- `bilingual-domain-docs.md`: proposed Spanish and English domain reference. A generator and CI drift check exist; editorial review, diagrams, links, and separation from the older mixed model reference remain open.
- `.specs/README.md` indexes these four files. No `.specs/backlog/tickets.toml`, initiative specs, or brainstorm artifacts exist yet. A later planning stage should create a ticket with stable requirements, constraints, boundaries, and verification before any build session.

## Audit limits and open questions

- This audit did not start Compose, query the API, run tests, or inspect a mobile browser. File presence is not proof that the feature works in deployment.
- Open question: which pending `.specs/` item should become the first formal initiative/story under the BMad directory contract?
- Open question: should the full API HTTP suite become a release gate after its MongoDB setup and existing failures are resolved?

## Catalog epic retrospective update (2026-11-26)

The BMad board now lives in `.specs/backlog/tickets.toml`, with initiative and epic story boards under `.specs/initiative-*/`. The earlier “no tickets” statement above describes the original deep-recon snapshot, not the current workspace.

The mobile catalog-access epic is DONE by explicit user sign-off. Product/variant routes use dedicated catalog surface components; Marcas/Categorías keep local page implementations with matching compact headers, full-width search, labeled create actions, and the shared `CatalogCsvDialog` reached through Más. The default layout supplies `AppBar` and `AppNavigationDrawer` to all four owner catalog pages. Scanner camera-failure paths expose manual entry in the scanner page and variant UPC editor.

Architecture drift: the owner-only Catálogo drawer link planned in UX-07 was not implemented, despite the user's DONE closure. The owner dashboard still links to the catalog hub, and the missing direct drawer shortcut is recorded in `.specs/backlog/deferred-work.md`. Device/browser evidence for UX-10/11 and several other HITL stories was not independently recorded with user sign-off. This retrospective changes no application source or deployment contract.

## Variant-management epic retrospective update (2026-11-26)

The mobile variant-management epic is DONE by explicit user sign-off on UX-10 and UX-16. Variant detail has a full-height metadata editor, a compact management area with price/details/packaging editing, analytics and activation actions, a separate inventory-management route for restock and reorder point, and a product-inventory link when stock is shared. The cart footer remains one primary action. The archived UX-16 backlog supplies this screen contract; the initiative's existing `arch-spine.md` addresses catalog UX-07–09 only, so no variant-specific architecture spine was available to compare.

Separate iOS/Android keyboard and phone-flow evidence was not recorded with the UX-10/16 closure. The board's review notes retain that limit. No application source or deployment contract changed during this retrospective.

## Demo-data fixture update (2026-11-27)

The demo-data initiative is approved on the master board. DEMO-01 provides `lolypos/scripts/seed_demo_shift.py` for a selected existing `[UX-DEMO:]` store, active member, and per-variant item. DEMO-02 adds `--scenario ux22` for same-store API setup of store/staff/catalog, mixed per-variant and shared stock, uniform or exponential multi-product historical sales, report verification, and a same-worker current open shift when credentials and schedule permit. The fixture is scoped to synthetic UI/read-model review; it does not exercise live checkout authorization. DEMO-01 and DEMO-02 are DONE by user sign-off (2026-12-04 and 2026-11-28).

The focused `lolypos/tests/test_seed_demo_shift.py` can run as Python `unittest` without writing to MongoDB. A disposable `lolypos_demo` smoke run verified 24 sales, an eight-hour report, and final stock. The local Poetry environment was missing pytest and dependency installation could not reach PyPI, so the usual API pytest gate was not run in this build. The Docker API image has runtime dependencies but no pytest; its one-off Compose container can run the script when `lolypos/scripts` and an output directory are mounted. See the [DEMO-01 build plan](initiative-demo-data/epic-shift-demo-fixture/story-demo-01-plan.md) for the exact command.

For DEMO-02, the local Poetry environment now runs pytest: 12 fixture tests and 84 domain/bootstrap tests passed. The examples in `lolypos/seed_store.sh` mount the script and output into the local Compose service. The DEMO-02 naming follow-up added safe generated names, name-or-ID reuse, explicit credential fallback, and resolved-worker live sign-in. Eighteen focused fixture tests pass. The Compose stack is available, but demo owner/worker credentials are unset in this session; its authenticated API, transaction, and report path still need a local disposable-stack check. See the [DEMO-02 build plan](initiative-demo-data/epic-shift-demo-fixture/story-demo-02-plan.md).

## UX-22 top products update (2026-11-28)

The owner report now keeps its full saved variant breakdown and displays a configurable top K distinct products (default 3) by combined units and exact revenue. A new nullable `product_id` flows through report generation, persistence, and API responses; old reports resolve missing IDs with one store-scoped variant lookup. Resolved rows link to overall product analytics. The owner's personal profile settings persist K (integer 1–20); the report route preserves the selected report across analytics navigation and Refresh, including older report-list pages. The [UX-22 build plan](initiative-mobile-ux/epic-checkout-operations/story-ux-22-top-products-plan.md) records 88 backend domain/bootstrap tests, four focused report tests, 179 UI tests, type-check, and build. Mongo-dependent identity HTTP cases and separate phone, keyboard, and browser review evidence remain unverified. The user explicitly marked UX-22 DONE on 2026-11-28, completing the checkout operations epic; its [retrospective](initiative-mobile-ux/epic-checkout-operations/epic-checkout-operations.md) found no material architectural drift.

## UX-14 owner dashboard update (2026-11-29)

The owner dashboard now uses its compact management grid as the sole default mode and displays operation, financial, rolling-period, and top-variant information below in profile-defined order. `exploration.dashboard_layout` is an additive per-owner settings field with defaults for older profiles and validation on PATCH. The dashboard editor saves through `/profile/me/settings` without changing the unrelated `appearance.compact_mode` field; the obsolete device-local dashboard compact toggle is removed. The [UX-14 build plan](initiative-mobile-ux/epic-dashboard/story-ux-14-plan.md) records API/UI checks. The user reported testing UX-14 and explicitly marked it DONE on 2026-11-29, closing the [dashboard epic](initiative-mobile-ux/epic-dashboard/epic-dashboard.md). Separate phone-width, Android/iOS drag, keyboard, browser Back, and cross-device evidence was not recorded; the retrospective found no material architectural drift.

## NOTIF-04 core notification verification update (2026-11-29)

`lolypos/tests/test_notifications.py` now exercises the existing notification HTTP routes against persisted MongoDB records. Four tests cover two users and stores, store-access denial, recipient-scoped seen/read state, server cutoffs and late arrivals, repeated bulk actions, and a deleted catalog destination. The focused run passed 4/4 against an isolated disposable MongoDB container; domain/bootstrap checks passed 98/98. No production notification contract changed. See the [NOTIF-04 build plan](initiative-notifications-platform/epic-core-notifications/story-notif-04-plan.md) for the test command and environment note. The user marked NOTIF-04 DONE on 2026-11-30.


## NOTIF-06 foreground arrival cue update (2026-11-30)

The bell now shows one red unseen-count badge, capped at `99+`, for the active store. A newly increased foreground count after the initial baseline triggers one 420 ms bell animation and a short, low-volume Web Audio chime when the browser allows audio. The animation respects reduced-motion settings. A device-local sound switch and preview in Settings are independent of Web Push. An open window refreshes counts after a service-worker push message and on focus; the existing 60-second poll remains the fallback. Store changes and stale count responses do not replay a cue. The UI suite passed 189/189 tests, type check and production build passed, and targeted new-file ESLint passed. The user marked NOTIF-06 DONE on 2026-11-30, closing the core notifications epic. Separate desktop/phone/Android/iOS arrival-timing, audio, accessibility, and reduced-motion results were not supplied with that sign-off; see the epic retrospective for the evidence limit.

## INV-03 inventory alert threshold update (2026-11-30)

The approved INV-05 policy is now BUILT in INV-03: a product or variant reorder point of 0 or explicit null disables low-stock and out-of-stock notices, while enabled alerts require a positive point. The API stores disabled null as the existing integer 0, so no database migration was needed. `StockLevel.is_low_stock` covers only positive stock at or below a positive point; the inventory notification projector handles stock 0 as a separate out-of-stock stage and resolves an active episode when a threshold is disabled on a write or sweep. Product/variant editors explain and validate the value. Isolated MongoDB tests cover processed sale, adjustment, restock, threshold changes, retries, product/variant scopes, two stores and recipients; the UI type check, 189 tests and build passed. The full catalog integration file had one unrelated product search/category-path failure; focused changed-route tests passed. INV-04 device push and INV-06 second zero-stage delivery remain separate stories. See the [INV-03 build plan](initiative-notifications-platform/epic-inventory-reorder-alerts/story-inv-03-plan.md).

## INV-04 optional push verification update (2026-11-30)

The store-scoped optional Web Push dispatcher now checkpoints a successful browser subscription for each notification recipient delivery, avoiding a repeated send to that device when another subscribed device needs a retry. Successful delivery retains `push_sent_at`. Tests cover per-store opt-in/out, permission denial, active staff eligibility, endpoint expiry, retry dedupe, and service-worker inbox navigation. API domain/bootstrap tests passed 103/103; UI tests passed 193/193, as did type check and build. The built `sw.js` imports `push-sw.js`. The checked local deployment env has no VAPID values and this workspace has no browser or connected phone; HTTPS installed-PWA Android/iOS delivery was not verified. See the [INV-04 build plan and HITL checklist](initiative-notifications-platform/epic-inventory-reorder-alerts/story-inv-04-plan.md). INV-04 remains BUILT until the user reviews device evidence.

## INV-06 zero-stock escalation update (2026-11-30)

Inventory alert episodes now hold separate low and zero notice IDs. Low-to-zero produces one critical `inventory.out_of_stock` inbox row per eligible owner/manager and an independent push attempt; direct-to-zero produces only that stage. Reconciliation, retry, and return to zero within the same episode preserve notice and recipient identity. The zero-stage push contains only an RFC 8291 encrypted opaque tag so the service worker displays it separately from the generic low-stock notice. A disposable MongoDB run passed 21 inventory/notification integration tests; Python domain/bootstrap passed 108, UI passed 194, and type check/build passed. Installed-browser/device display and opt-in/out behavior remain HITL; INV-06 is BUILT, not DONE. See the [INV-06 build plan](initiative-notifications-platform/epic-inventory-reorder-alerts/story-inv-06-plan.md).

## NOTIF-08 trusted publisher update (2026-11-30)

The server now has a controlled Spanish notification type registry and an internal publisher for verified system or authenticated store-user senders. It validates source, parameters, role and active membership, explicit personal recipients, and safe destinations before writing stable notice and recipient IDs. Retries preserve attention and push state. The existing store notification list adds a sender label, with `Origen no disponible` for unverified legacy records. Personal storage exists, while personal feed and device push remain separate stories. The [NOTIF-08 build plan](initiative-notifications-platform/epic-notification-expansion/story-notif-08-plan.md) records 110 passing domain/bootstrap checks and 27 connected notification/inventory integration tests against a disposable MongoDB replica set.

## NOTIF-18 personal notification API update (2026-12-01)

The API now provides recipient-authorized `/api/v1/notifications/me` list, grouped counts, seen-all, read-all, individual read, and detail routes. With an authorized active store selected, the feed combines that store and explicit personal notices once; without a store it returns personal only. Store access is checked for every selected-store operation. Server cutoffs preserve later arrivals, and detail omits deleted or unsafe inventory destinations while retaining the notice text. The existing store notification routes remain compatible. The [NOTIF-18 build plan](initiative-notifications-platform/epic-notification-expansion/story-notif-18-plan.md) records 110 passing domain/bootstrap and 31 connected notification/inventory MongoDB tests. Combined UI and personal push remain separate stories.

## Web Push runtime and deployment recon

- Vite PWA injects `registerSW.js` into the production page. It registers `/sw.js` at root scope, and Workbox imports `/push-sw.js`. The running UI serves all three files. Settings checks for a secure context and a ready registration, fetches the VAPID public key from the selected store or personal API, and subscribes through `PushManager` after browser permission. LolyPos keeps separate server-side opt-ins for each store and for personal notices on the same browser subscription. The worker handles `push` and `notificationclick`, shows generic copy, notifies open windows to refresh counts, and opens same-origin notification detail or the inbox. See [Vite PWA configuration](../lolypos-ui/vite.config.mts), [Settings subscription logic](../lolypos-ui/src/composables/usePushNotifications.ts), and [push worker](../lolypos-ui/public/push-sw.js).
- Both API scopes expose `push-config`, subscription creation, status, and removal under `/api/v1`. MongoDB stores the endpoint and browser encryption keys in `notification_push_subscriptions` by authenticated user and scope. FastAPI starts a dispatcher that checks pending recipient records every 30 seconds by default. The dispatcher rechecks type preferences, subscription scope, and current role and store eligibility. It posts an encrypted opaque marker with HTTPX, an ES256 VAPID token from PyJWT, and P-256/AES-GCM cryptography. There is no `pywebpush` dependency. It checkpoints successful subscriptions and deletes stored subscriptions on HTTP 404 or 410. See [store API](../lolypos/src/lolypos/contexts/notification/api/router.py), [personal API](../lolypos/src/lolypos/contexts/notification/api/personal_router.py), [dispatch loop](../lolypos/src/lolypos/background/notification_push.py), and [transport](../lolypos/src/lolypos/contexts/notification/infrastructure/push.py).
- Root Compose injects `LOLYPOS_VAPID_PRIVATE_KEY` and `LOLYPOS_VAPID_SUBJECT` through the API service's environment file. The backend derives and serves only the public key. Keep the private key stable and recreate the API container to apply environment-file edits. The checked local file had both settings and was modified after the running API container was created. Both settings were absent or empty in that container, so the published Push routes were present but delivery was disabled. The Compose UI listens on plain HTTP and terminates no TLS. For device testing away from localhost, serve the UI and its `/api/` proxy on the same HTTPS origin. The running Nginx serves `/sw.js`, `/push-sw.js`, and `/registerSW.js` with a one-year immutable cache policy. Those paths stay the same across builds, so cached registration and imported push code can lag a deployment. See [Compose services](../docker-compose.yml), [Nginx configuration](../lolypos-ui/nginx.conf), and [browser notification setup](../docs/deployment/docker.md#browser-notifications).
- Verification passed 39 Python tests (9 push unit, 20 integration, and 10 test-sender CLI tests) and 12 Vitest tests. The Mongo-backed checks used a disposable replica set after a standalone MongoDB run could not execute a transaction test. The unit suite exercises real encryption and VAPID JWT generation with an intercepted HTTP request. The integration and CLI suites exercise persisted state and delivery decisions without contacting a push provider. Vitest uses simulated browser and service-worker APIs. Live provider delivery and desktop, Android, and iOS display and click-through remain unverified. [NOTIF-24](initiative-notifications-platform/epic-notification-expansion/tickets.toml) tracks deployment configuration, worker cache revalidation, and live device checks.

### NOTIF-24 deployment update

The Compose API health probe checks OpenAPI and validates VAPID when the API environment file supplies a private key. An isolated stack was healthy with a valid key or with push disabled, and unhealthy with a malformed key or a configured key missing its subject. The derived key stayed stable across restart. Nginx now gives `/sw.js`, `/push-sw.js`, and `/registerSW.js` explicit no-cache, no-store, and revalidation headers while keeping immutable caching on hashed assets. The headers were measured on an isolated Nginx serving production build assets. The shared stack was left running as found. See the [build and physical device checklist](initiative-notifications-platform/epic-notification-expansion/story-notif-24-plan.md).

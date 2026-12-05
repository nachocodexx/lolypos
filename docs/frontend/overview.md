# Frontend overview

The `lolypos-ui/` directory contains the Vue 3, Vite, TypeScript, Vuetify, and Pinia application. `src/main.ts` starts the app; `src/pages/`, `src/components/`, and `src/stores/` organize the screens and state.

The UI calls the FastAPI `/api/v1` endpoints through `src/composables/useLolyposApi.ts` and store modules. In a deployed container, Nginx forwards `/api/` to the `lolypos` Compose service. `VITE_LOLYPOS_API_URL` is available for local development against a separately running API.

Build the production bundle from `lolypos-ui/` with `pnpm run build-only`; the root Compose build uses its Dockerfile. The production image serves the generated files with Nginx.

# Local development

## API

Install Python 3.11 or newer and Poetry. From `lolypos/`:

```bash
poetry install
poetry run uvicorn lolypos.server:app --reload --port 20000
poetry run pytest
```

The API reads process environment variables, then `LOLYPOS_ENV_FILE_PATH` if set, then its local `.env`. See [configuration](configuration.md). It needs MongoDB and, for Xolo-backed authentication, the pinned Xolo service. The root Compose stack can supply these dependencies.

## UI

Install Node.js 22 and pnpm 11.5.2. From `lolypos-ui/`:

```bash
pnpm install --frozen-lockfile
pnpm dev
pnpm run type-check
pnpm exec vitest run
```

Vite serves the UI on port 3200. For local development, `VITE_LOLYPOS_API_URL` in `lolypos-ui/.env` may point to the API host URL. The deployed UI uses the same-origin `/api/` proxy and has no fixed API hostname built into its JavaScript.

Copy `lolypos-ui/.env.example` to `lolypos-ui/.env` when running the API separately.

## Documentation

From the repository root, install Zensical 0.0.24 and run:

```bash
zensical serve -f zensical.toml
```

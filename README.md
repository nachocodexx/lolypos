# LolyPos

LolyPos is a point of sale system for small businesses. This repository brings the FastAPI server and Vue application together with a single Docker Compose deployment. Xolo provides authentication and authorization as a versioned external image.

| Path | Purpose |
| --- | --- |
| `lolypos/` | Python API, domain logic, and tests |
| `lolypos-ui/` | Vue 3 application and tests |
| `docker-compose.yml` | Complete application stack, including the external Xolo admin UI |
| `deploy/` | Environment templates and deployment commands |
| `docs/` | Shared project documentation |

## Run the stack

Install Docker with Compose, then prepare the environment:

```bash
./deploy/setup-env.sh
```

Edit `deploy/env/xolo.env` and `deploy/env/lolypos.env`, especially the Xolo platform bootstrap password, LolyPos account ID, API key, and signing secrets. Set images, ports, and volume names in `deploy/env/compose.env`. The Compose stack uses the pinned Xolo image `nachocode/xolo:api-0.1.0a8`. Its registry must be accessible to your Docker installation. The templates include the Xolo 0.1.0a8 settings; the actual `.env` files are ignored by Git. Review the [Xolo upgrade guide](docs/deployment/xolo-upgrade.md) before starting an existing Xolo database with this version.

```bash
./deploy.sh config --quiet
./deploy.sh
```

Open the POS UI at `http://localhost:8080` and the Xolo admin UI at `http://localhost:3002`. The API OpenAPI document is available at `http://localhost:20000/openapi.json` on the host. The UI proxies `/api/` to the API inside `lolypos-net`. Xolo's API is exposed locally at `http://localhost:10001` for its admin UI. Run `./deploy.sh build` to build the two project images without starting services; run `./deploy.sh down` to stop containers without removing database volumes.

## Develop each component

```bash
cd lolypos && poetry install && poetry run uvicorn lolypos.server:app --reload --port 20000
cd lolypos-ui && pnpm install && pnpm dev
```

The UI's local `.env` can point at a locally running API. Production images use the same-origin `/api/` proxy. See [local development](docs/deployment/local.md) and [Docker deployment](docs/deployment/docker.md) for details.

## Documentation and releases

The shared documentation is in [`docs/`](docs/index.md), including [Spanish](docs/es/domain/reference.md) and [English](docs/en/domain/reference.md) domain references. Run `python3 deploy/generate-domain-reference.py` after changing domain models, then `zensical build -f zensical.toml` with Zensical 0.0.24. GitHub Actions builds the API and UI on pull requests and publishes both images to GHCR on `v*` tags. The docs workflow publishes this site to GitHub Pages on documentation changes.

Owners and managers receive low-inventory alerts in the in-app notification inbox. Browser push is optional and requires VAPID configuration and each user's permission; see [deployment guidance](docs/deployment/docker.md#browser-notifications).

Pending reviews and project backlogs live in [`.specs/`](.specs/README.md).

See [repository migration](docs/deployment/repository-migration.md) for the clean Git snapshot procedure. The API release gate currently runs domain and environment tests; the full API suite still needs repair before it can serve as a release gate.

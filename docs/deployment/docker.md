# Docker deployment

The root `docker-compose.yml` deploys the POS UI and API, Xolo API and admin UI, two MongoDB instances, and Redis as one stack. Xolo is an external dependency: Compose pulls `nachocode/xolo:api-0.1.0a8` and `nachocode/xolo:ui-0.1.0a8` by default. Neither Xolo image is built by this repository. For an existing Xolo database, follow the [Xolo upgrade guide](xolo-upgrade.md) before deploying the full stack.

The Xolo database, cache, data, and log volumes use `lolypos-xolo-*` names by default. If an older deployment used `xolo-*` volume names, decide whether to migrate its data before changing `XOLO_*_VOLUME_NAME` in `deploy/env/compose.env`. A fresh volume starts an empty Xolo database and requires an account and API key for LolyPos.

## Prepare

```bash
./deploy/setup-env.sh
```

The script creates missing files from `deploy/env/*.env.example`; it does not overwrite existing settings. Set the Xolo signing and license secrets and the LolyPos account ID and Xolo API key in the generated env files. The Compose service names `xolo`, `xolo-db`, `xolo-cache`, and `lolypos-db` are the internal DNS names. Keep the two app database URLs pointed at their respective database services. `deploy/env/compose.env` selects images, host ports, network names, and volume names.

The POS services and Xolo admin UI use `lolypos-net`. The Xolo MongoDB, Redis cache, and replica-set initializer use `xolo-net`. The Xolo API joins both networks so LolyPos can call it while its database and cache stay on `xolo-net`.

LolyPos MongoDB now starts as the single-node replica set `lolypos-rs`; `lolypos-db-init` initializes it before the API starts. Inventory event processing uses MongoDB transactions to save stock changes and reorder alerts together. Keep `LOLYPOS_MONGODB_URI` pointed at `lolypos-db` with `?replicaSet=lolypos-rs`. If reusing an older standalone MongoDB volume, check the replica-set initializer logs and restart the stack after initialization. Back up the volume before migrating an existing deployment.

The templates contain the settings used by the unified stack, including the account, API key, platform administrator, and session settings needed by Xolo 0.1.0a8. Actual `.env` files are ignored by Git; only templates belong in the repository.

## Browser notifications

The in-app inbox works without browser push. To enable optional Web Push, set `LOLYPOS_VAPID_PRIVATE_KEY` to a base64url-encoded 32-byte P-256 private scalar and `LOLYPOS_VAPID_SUBJECT` to a contact URI such as `mailto:ops@example.com` in `deploy/env/lolypos.env`. Generate a key with the backend's Python environment:

```bash
cd lolypos
poetry run python -c 'import base64; from cryptography.hazmat.primitives.asymmetric import ec; key=ec.generate_private_key(ec.SECP256R1()); print(base64.urlsafe_b64encode(key.private_numbers().private_value.to_bytes(32,"big")).decode().rstrip("="))'
```

Store the private key outside Git and keep it stable across deployments. After editing the environment file, run `./deploy.sh up --force-recreate lolypos` so Compose loads it into the API container. API health checks validate the VAPID key when it is set. Confirm push readiness in **Configuración → Notificaciones push** without printing the private key. Eligible staff can enable push for each store or for personal notices.

For desktop and phone checks, put the UI behind an HTTPS origin that also serves the existing `/api/` proxy. Localhost can be used for a local browser check. Grant browser notification permission and use the installed PWA on iOS. The stable service worker URLs `/sw.js`, `/push-sw.js`, and `/registerSW.js` are served with `Cache-Control: no-cache, no-store, must-revalidate` so browsers can fetch updates. Versioned build assets retain their cache policy.

## Start and inspect

```bash
./deploy.sh config --quiet
./deploy.sh
./deploy.sh logs lolypos
```

The POS UI listens on port 8080 by default; the Xolo admin UI listens on `127.0.0.1:3002` and calls the Xolo API through `127.0.0.1:10001`. The POS API is exposed on `127.0.0.1:20000` for diagnostics. Nginx serves the POS UI and proxies browser requests under `/api/` to the POS API. Set `XOLO_CORS_ALLOW_ORIGINS` to include the admin UI origin when using it from a browser.

## Upgrade and data

Set `LOLYPOS_IMAGE` and `LOLYPOS_UI_IMAGE` in `deploy/env/compose.env` to the matching published version tags, run `./deploy.sh pull`, then `./deploy.sh up` to start existing images. `./deploy.sh` builds the API and UI locally and starts the full stack. Xolo upgrades are separate: change `XOLO_IMAGE` only after testing compatibility with the API.

Database and application data use named volumes. The names match the former Compose defaults to support migration on the same Docker host. Back up MongoDB and the relevant data volumes before replacing a live deployment. `./deploy.sh down` stops the stack without deleting volumes; avoid `down -v` for deployed data.

The old `lolypos/lolypos.yml` is a separate Mongo replica-set experiment and is not part of this stack.

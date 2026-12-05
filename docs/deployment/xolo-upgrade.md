# Upgrade Xolo to 0.1.0a8

The stack pins the external API image `nachocode/xolo:api-0.1.0a8` and LolyPos pins the `xolo==0.1.0a8` Python client. The API image and client should be upgraded together. The image tag and package version were checked against the [Xolo release instructions](https://github.com/muyal-research-group/xolo-api/blob/master/docs/releases.md) and the [client package definition](https://github.com/muyal-research-group/xolo-api/blob/master/xolo-client/pyproject.toml).

## Configuration changes

- Set `LOLYPOS_XOLO_ACCOUNT_ID` and `LOLYPOS_XOLO_API_KEY` in `deploy/env/lolypos.env`. The 0.1.0a8 client requires an account ID and uses the API key for signup, sign-in, user deletion, and authorization calls. The key needs `users` and `abac` scopes, plus `rbac` if LolyPos uses role checks. An `all` key covers normal feature scopes, but does not grant trusted `service` access.
- Keep `LOLYPOS_XOLO_DEFAULT_SCOPE` aligned with a scope defined in the selected Xolo account. `LOLYPOS_XOLO_SECRET` is retained for compatibility but is not the account credential.
- Set `XOLO_PLATFORM_BOOTSTRAP_PASSWORD` to at least 12 characters in `deploy/env/xolo.env` before first startup with 0.1.0a8. Xolo creates the first platform administrator when its platform-user collection is empty; startup fails without a valid bootstrap password. The platform user must change that password after first sign-in. Review platform session cookie settings when serving the console through HTTPS.
- Xolo's MongoDB now runs as a single-node replica set named `xolo-rs`. `XOLO_MONGODB_URI` includes `replicaSet=xolo-rs`. This is required for authorization v2's transactional group changes.

The [upstream authentication guide](https://github.com/muyal-research-group/xolo-api/blob/master/docs/authentication-and-admin.md), [configuration guide](https://github.com/muyal-research-group/xolo-api/blob/master/docs/configuration.md), and [client guide](https://github.com/muyal-research-group/xolo-api/blob/master/xolo-client/docs/client.md) describe these settings.

## Existing Xolo data

Back up the Xolo MongoDB and its named volume before changing the image. On an existing standalone MongoDB volume, start MongoDB with the replica-set setting and initialize it:

Check `XOLO_MONGO_VOLUME_NAME` in `deploy/env/compose.env` first. The default `lolypos-xolo-mongodb-data` is a new, isolated volume. An older `xolo-mongodb-data` volume may belong to another Compose project; never mount it into two running MongoDB containers. Stop the old owner before a planned data migration, or keep the isolated volume and provision a new Xolo account and API key.

```bash
docker compose --env-file deploy/env/compose.env up -d xolo-db xolo-cache
docker compose --env-file deploy/env/compose.env run --rm xolo-db-init
```

Confirm `db.hello().isWritablePrimary` on `xolo-db`. Then run Xolo's migration against the existing database, first in dry-run mode:

```bash
docker compose --env-file deploy/env/compose.env run --rm --no-deps xolo python scripts/migrate_authorization.py --dry-run
docker compose --env-file deploy/env/compose.env run --rm --no-deps xolo python scripts/migrate_authorization.py
```

Resolve any reported group-name collisions before the second command. The upstream [authorization migration notes](https://github.com/muyal-research-group/xolo-api/blob/master/docs/service-integrations.md) say the migration creates backup collections and a completion marker. It also handles legacy ABAC matching and old RBAC assignments. Do not run the migration against the POS MongoDB; it is only for Xolo's database.

After migration, run `./deploy.sh` and verify sign-in, token refresh, logout, new user provisioning, store policy creation, and an allowed and denied store action. The current LolyPos code uses account-scoped user and ABAC calls; it does not use Xolo's moved group-management routes. New LolyPos policies use exact subject, store resource, and action values, which should continue to match under `glob_v2`; the live authorization checks confirm this against the migrated data.

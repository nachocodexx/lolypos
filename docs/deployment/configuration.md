# Configuration and Logging

## Env-file loading

LolyPos loads environment configuration through `python-dotenv` in `src/lolypos/shared/envs/bootstrap.py`.

Startup order:

1. if `LOLYPOS_ENV_FILE_PATH` is set, load that file
2. otherwise load the repository `.env` file when it exists
3. keep already-exported process env vars authoritative
4. fall back to code defaults

That means shell exports still win over dotenv values:

```bash
export LOLYPOS_TITLE="From shell"
LOLYPOS_ENV_FILE_PATH=../deploy/env/lolypos.env poetry run uvicorn lolypos.server:app --reload --port 20000
```

If `LOLYPOS_ENV_FILE_PATH` points to a missing file, startup fails immediately.

## Logging model

`src/lolypos/log/__init__.py` provides the project logger wrapper.

The logger emits structured payloads with a shared base schema:

- `timestamp`
- `level`
- `logger_name`
- `module`
- `function`
- `line_number`
- `process_id`
- `thread_name`
- `event`
- optional operation context such as `store_id`, `shift_id`, `sale_id`, `variant_id`, or `user_profile_id`

## Placement policy

The repository uses a **boundary-focused** logging policy:

1. application/use-case boundaries log starts, key decisions, and final outcomes
2. repositories and external auth/integration services log I/O boundaries and outcomes
3. pure domain entities/value objects should stay mostly free of blanket debug logs

This gives broad observability without turning every tiny method into noise.

## File logging behavior

LolyPos uses two distinct file-oriented behaviors:

1. the main log file is for **final per-operation `INFO` summaries**
2. the error log file is for `ERROR` and above

This keeps the persistent summary log compact while allowing the console to remain verbose for debugging.

When Rich console mode is enabled, level colorization can be added without changing the actual structured payload text. Colors stay console-only.

## Notification configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `LOLYPOS_VAPID_PRIVATE_KEY` | unset | Optional base64url P-256 private key for browser push |
| `LOLYPOS_VAPID_SUBJECT` | `mailto:contact@example.com` | Contact URI in the VAPID token |

The inbox requires no extra environment variables. The push worker remains idle until both VAPID values are configured. See [Docker deployment](docker.md#browser-notifications) for key generation and browser requirements.

## Logging configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `LOLYPOS_LOG_LEVEL` | `DEBUG` | Base logger level |
| `LOLYPOS_LOG_DISABLED` | `0` | Disable logger output |
| `LOLYPOS_LOG_CONSOLE_LEVEL` | `DEBUG` | Console handler level |
| `LOLYPOS_LOG_TO_FILE` | `0` | Enable summary log file |
| `LOLYPOS_LOG_PATH` | `.lolypos/log` | Log directory |
| `LOLYPOS_LOG_FILENAME` | `lolypos` | Base filename for summary/error logs |
| `LOLYPOS_LOG_OUTPUT_PATH` | unset | Explicit path for the summary log file |
| `LOLYPOS_LOG_ERROR_FILE` | `0` | Enable dedicated error log file |
| `LOLYPOS_LOG_ERROR_OUTPUT_PATH` | unset | Explicit path for the error log file |
| `LOLYPOS_LOG_ROTATION_WHEN` | `midnight` | Timed rotation cadence |
| `LOLYPOS_LOG_ROTATION_INTERVAL` | `1` | Timed rotation interval |
| `LOLYPOS_LOG_JSON_INDENT` | `0` | Pretty-print JSON when greater than zero |
| `LOLYPOS_LOG_USE_RICH` | `0` | Enable Rich console logging |
| `LOLYPOS_LOG_COLORIZE` | `1` | Enable Rich-only level colorization without changing payload text |

## Optional Rich support

Rich is optional and not required for server/runtime usage.

Install it when you want enhanced local console rendering:

```bash
poetry install --extras rich
```

Then enable it with:

```bash
export LOLYPOS_LOG_USE_RICH=1
```

## Practical example

```bash
LOLYPOS_ENV_FILE_PATH=deploy/env/lolypos.app.prod.env \
LOLYPOS_LOG_TO_FILE=1 \
LOLYPOS_LOG_ERROR_FILE=1 \
LOLYPOS_LOG_PATH=.lolypos/log \
poetry run uvicorn lolypos.server:app --reload --port 20000
```

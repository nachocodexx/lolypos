#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$root"

command="${1:-deploy}"
if [[ $# -gt 0 ]]; then shift; fi

if [[ "$command" == help || "$command" == --help || "$command" == -h ]]; then
  echo "Usage: ./deploy.sh [deploy|build|up|down|restart|pull|ps|logs|config] [options]"
  echo "  deploy  Build API and UI, then start and wait for the entire stack (default)"
  echo "  up      Start existing images without rebuilding"
  exit 0
fi

./deploy/setup-env.sh
compose_env="$root/deploy/env/compose.env"
compose=(docker compose --env-file "$compose_env" --file "$root/docker-compose.yml")

check_required_value() {
  local file="$1" key="$2" value
  value="$(sed -n "s/^${key}=//p" "$file" | tail -n 1)"
  if [[ -z "$value" || "$value" == CHANGE_ME ]]; then
    echo "Set $key in ${file#"$root"/} before deployment." >&2
    exit 1
  fi
}

check_secrets() {
  local key
  for key in XOLO_LICENSE_SECRET_KEY XOLO_SUPER_ADMIN_TOKENS XOLO_JWT_SECRET XOLO_PLATFORM_BOOTSTRAP_PASSWORD; do
    check_required_value "$root/deploy/env/xolo.env" "$key"
  done
  local bootstrap_password
  bootstrap_password="$(sed -n 's/^XOLO_PLATFORM_BOOTSTRAP_PASSWORD=//p' "$root/deploy/env/xolo.env" | tail -n 1)"
  if (( ${#bootstrap_password} < 12 )); then
    echo "XOLO_PLATFORM_BOOTSTRAP_PASSWORD must contain at least 12 characters." >&2
    exit 1
  fi
  check_required_value "$root/deploy/env/lolypos.env" LOLYPOS_XOLO_ACCOUNT_ID
  check_required_value "$root/deploy/env/lolypos.env" LOLYPOS_XOLO_API_KEY
}

case "$command" in
  deploy)
    check_secrets
    "${compose[@]}" config --quiet
    "${compose[@]}" up -d --build --wait "$@"
    "${compose[@]}" ps
    ;;
  build) "${compose[@]}" build lolypos lolypos-ui "$@" ;;
  up)
    check_secrets
    "${compose[@]}" up -d --no-build --wait "$@"
    "${compose[@]}" ps
    ;;
  down) "${compose[@]}" down "$@" ;;
  restart) "${compose[@]}" restart "$@" ;;
  pull) "${compose[@]}" pull "$@" ;;
  ps) "${compose[@]}" ps "$@" ;;
  logs) "${compose[@]}" logs -f "$@" ;;
  config) "${compose[@]}" config "$@" ;;
  *) echo "Unknown command: $command. Run ./deploy.sh help." >&2; exit 2 ;;
esac

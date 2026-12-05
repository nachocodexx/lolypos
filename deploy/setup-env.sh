#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
for example in "$root"/deploy/env/*.env.example; do
  destination="${example%.example}"
  if [[ ! -e "$destination" ]]; then
    cp "$example" "$destination"
    echo "Created ${destination#"$root"/}"
  fi
done
echo "Review deploy/env/*.env before starting the stack."

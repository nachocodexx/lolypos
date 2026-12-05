#!/usr/bin/env bash
set -euo pipefail

# Produce a clean Git snapshot without importing the tracked credentials in old histories.
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target="${1:-}"
if [[ -z "$target" || -e "$target" ]]; then
  echo "Usage: $0 <new-empty-directory-path>" >&2
  exit 2
fi
mkdir -p "$target/lolypos" "$target/lolypos-ui"
target="$(cd "$target" && pwd)"

for component in lolypos lolypos-ui; do
  git -C "$root/$component" archive HEAD | tar -x -C "$target/$component"
done

# Apply the component edits made during the monorepo migration.
cp "$root/lolypos/.dockerignore" "$root/lolypos/Dockerfile" "$root/lolypos/README.md" \
  "$root/lolypos/pyproject.toml" "$root/lolypos/poetry.lock" "$target/lolypos/"
cp "$root/lolypos/src/lolypos/api/deps.py" "$target/lolypos/src/lolypos/api/deps.py"
for file in \
  src/lolypos/api/v1/router.py \
  src/lolypos/server.py \
  src/lolypos/background/notification_push.py \
  src/lolypos/background/notification_reconcile.py \
  src/lolypos/db/__init__.py \
  src/lolypos/contexts/inventory/application/use_cases.py \
  src/lolypos/contexts/inventory/domain/repository.py \
  src/lolypos/contexts/inventory/infrastructure/repository.py \
  src/lolypos/contexts/notification/__init__.py \
  src/lolypos/contexts/notification/api/__init__.py \
  src/lolypos/contexts/notification/api/router.py \
  src/lolypos/contexts/notification/domain/__init__.py \
  src/lolypos/contexts/notification/domain/models.py \
  src/lolypos/contexts/notification/infrastructure/__init__.py \
  src/lolypos/contexts/notification/infrastructure/push.py \
  src/lolypos/contexts/notification/infrastructure/projector.py; do
  mkdir -p "$target/lolypos/$(dirname "$file")"
  cp "$root/lolypos/$file" "$target/lolypos/$file"
done
cp "$root/lolypos/tests/domain/test_notification.py" "$target/lolypos/tests/domain/test_notification.py"
for file in AGENTS.md .dockerignore .env.example Dockerfile nginx.conf README.md \
  vite.config.mts public/push-sw.js \
  src/components/AppBar.vue \
  src/components/AppNavigationDrawer.vue \
  src/composables/useHardwareScanner.ts src/composables/useLolyposApi.ts \
  src/composables/usePushNotifications.ts \
  src/composables/__tests__/useHardwareScanner.test.ts \
  src/composables/__tests__/useLolyposApi.test.ts \
  src/features/catalog/ui.ts src/features/catalog/__tests__/ui.test.ts \
  src/features/catalog/ProductCatalogSurface.vue src/features/catalog/VariantCatalogSurface.vue \
  src/pages/addproduct.vue src/pages/customers.vue src/pages/expenses.vue src/pages/index.vue \
  src/pages/faq.vue src/pages/settings.vue \
  src/pages/shoppingcart.vue \
  src/pages/products/'[product_id]'/variants/'[variant_id]'.vue \
  src/pages/owner/inventory/products/'[product_id]'/variants/'[variant_id]'.vue \
  src/pages/notifications.vue src/stores/notifications.ts \
  src/pages/owner/shifts/index.vue src/pages/owner/shifts/reports.vue \
  src/pages/owner/staff.vue src/pages/shifts/open.vue \
  src/stores/auth.ts src/stores/settings.ts src/stores/tour.ts \
  src/typed-router.d.ts \
  src/stores/__tests__/auth.signup.test.ts src/stores/__tests__/cart.test.ts \
  src/stores/__tests__/shift.test.ts; do
  mkdir -p "$target/lolypos-ui/$(dirname "$file")"
  cp "$root/lolypos-ui/$file" "$target/lolypos-ui/$file"
done

# Remove old deployment and documentation copies, including tracked env files.
rm -rf "$target/lolypos/deploy" "$target/lolypos-ui/deploy" \
  "$target/lolypos/docs" "$target/lolypos/.github" "$target/lolypos-ui/.github"
rm -f "$target/lolypos/.env" "$target/lolypos-ui/.env" \
  "$target/lolypos-ui/.env.dev" "$target/lolypos-ui/.env.prod" \
  "$target/lolypos/docker-compose.yml" "$target/lolypos-ui/docker-compose.yml" \
  "$target/lolypos/zensical.toml" "$target/lolypos/deploy.sh" \
  "$target/lolypos-ui/deploy.sh" "$target/lolypos/xolo.yml" \
  "$target/lolypos-ui/build.sh"

cp "$root/AGENTS.md" "$root/README.md" "$root/docker-compose.yml" "$root/zensical.toml" "$root/deploy.sh" \
  "$root/.gitignore" "$target/"
cp -a "$root/docs" "$root/.github" "$root/.specs" "$target/"
mkdir -p "$target/deploy/env"
cp "$root/deploy/"*.sh "$target/deploy/"
cp "$root/deploy/generate-domain-reference.py" "$target/deploy/"
cp "$root/deploy/env/"*.env.example "$target/deploy/env/"

git -C "$target" init -b main
git -C "$target" add .
git -C "$target" add -f lolypos-ui/AGENTS.md
git -C "$target" -c user.name='LolyPos Migration' \
  -c user.email='migration@local.invalid' commit -m 'Combine LolyPos API and UI'
echo "Created monorepo snapshot at $target"

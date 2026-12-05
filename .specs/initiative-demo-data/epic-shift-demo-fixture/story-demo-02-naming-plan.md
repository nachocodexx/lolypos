# DEMO-02 naming and selector build plan

Status: BUILT on 2026-11-28, pending authenticated Compose and phone review. User authorized this DEMO-02 follow-up and the `seed_store.sh` parameter update. Source: [ticket](tickets.toml), [initiative](../initiative-demo-data.md), and [configurable-names architecture](../arch-revision-configurable-names.md).

## Contract

- Add explicit CLI fields for store/worker names, optional worker username, prefix, safe name format, and owner/worker credentials. A nonempty environment credential wins; otherwise use the corresponding CLI input. Live sign-in always uses the resolved staff username and checks its profile UUID.
- Fresh runs render `{prefix}:{name}` with prefix `DEMO` by default for new store, brand, category, product, and variant names. Reuse inputs match stored names exactly. Reject ambiguous/conflicting selectors, duplicate fresh store names, invalid templates, inactive/cross-database records before catalog/history writes.
- Preserve the old positional wrapper form and DEMO-01 path. Expose named wrapper options with comments and examples. Keep dry run read-only, retain actual UUIDs in the manifest and projected IDs in fresh preview.

## Files and verification

- `lolypos/scripts/seed_demo_shift.py`: arguments.
- `lolypos/scripts/demo_ux22.py`: safe renderer, resolver, credential fallback, manifest, live identity.
- `lolypos/seed_store.sh`: named parameter parsing and forwarding, comments.
- `lolypos/tests/test_demo_ux22.py`: rendering, resolver failures, fresh/reuse dry run and credential behavior.
- Run focused Python tests, CLI help/compile, and Bash syntax. Try local Compose smoke only if the disposable stack is accessible. Record limitations and leave ticket BUILT pending human phone review.

## Build evidence

- `poetry run pytest tests/test_demo_ux22.py tests/test_seed_demo_shift.py -o addopts='' -q`: 18 passed. Coverage includes safe template rendering, exact/ambiguous selectors, named fresh preview, an unmarked existing store, credential fallback, worker profile mismatch, and wrapper flag forwarding.
- `python3 -m compileall -q scripts/demo_ux22.py scripts/seed_demo_shift.py`, CLI `--help`, and `bash -n seed_store.sh` passed.
- The local Compose stack is up, but no demo owner/worker credentials are set in this session; authenticated preview and write/report smoke remain unverified. Human phone review remains HITL.

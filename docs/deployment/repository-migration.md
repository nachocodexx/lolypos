# Repository migration

The original `lolypos/` and `lolypos-ui/` checkouts were separate Git repositories. Their histories contain tracked deployment environment files with nonempty secret-like values. Importing either history into a public monorepo would retain those values even after deleting the files in a later commit.

Run the migration script from this workspace to create a new repository with one clean initial commit:

```bash
./deploy/create-monorepo.sh /path/to/new/lolypos-monorepo
```

The script exports the two source trees, applies the monorepo changes, removes duplicate deployment and documentation files, and includes only sanitized environment templates. It deliberately starts new Git history. Review the result, set a GitHub remote, and push the `main` branch when ready. Create release tags such as `v0.3.0a1` to publish `api-0.3.0a1` and `ui-0.3.0a1` images in GHCR. Configure GitHub Pages with **GitHub Actions** as its build source for the docs workflow.

Keep the old repositories available as archives for historical reference. Rotate any credentials that were committed in their environment files before exposing those repositories more broadly. To preserve old commit history safely instead, the histories must be filtered to remove credentials before import, and all affected credentials must still be rotated.

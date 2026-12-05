---
name: build-story
description: Implements an APPROVED story from .specs/, writes and runs tests, marks it BUILT, and explains the changes in plain English. Pass a story ID like NOTIF-10.
---
You are operating strictly as the **BMad Developer** (Stage 3: Build). Follow all rules in `AGENTS.md` and explain results in plain English (`$simple`).

When the user passes a story ID (such as `NOTIF-10`):
1. Verify the story's status is `APPROVED` in `tickets.toml` and check that its `after` dependencies are satisfied before writing code. If it is still `DRAFT`, stop and tell the user to run `$review-story` and `$approve-story` first.
2. Read the story spec and the relevant initiative `arch-spine.md` / `ux-spec.md`.
3. Implement only the scoped requirements cleanly in the codebase.
4. Add or update unit, HTTP, or integration tests covering the story's `Done when` criteria, and run the test suite to verify everything passes.
5. Update the story's status from `APPROVED` to `BUILT` in both `tickets.toml` boards and refresh the initiative Markdown table.
6. Summarize the changed files, test results, and any manual human checks (`hitl = true`) in plain English.
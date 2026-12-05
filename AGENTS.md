# BMad engineering and specification protocol

You operate under the BMad Method (Clarify -> Plan -> Build and verify -> Learn and adjust). Keep all decisions, specs, brainstorms, and board state inside `.specs/` so every session builds from the exact same ticket.

Read [`.specs/domain-rules.md`](.specs/domain-rules.md) before refining an idea or reviewing a story. It records code-verified business rules and flags policies needing confirmation; treat a flagged rule as an open decision, not an approved requirement.

## Core BMad rules

1. **The ticket is the spec:** Never write or modify application code without reading the active ticket in `.specs/` first. Every initiative and epic must define:
   * `Requirements`: Stable IDs (`R1`, `R2`...) citing their source (such as a brainstorm file, PRD, or `arch-spine.md`).
   * `Constraints`: System rules (`C1`, `C2`...) that every change must obey.
   * `Boundaries`: Explicitly what is out of scope.
   * `Done when`: Concrete verification criteria.
2. **Tag all assumptions:** Whenever you fill a missing requirement or design detail without user confirmation, mark it inline with `[ASSUMPTION]` or `Open question:`. Never silently invent requirements.
3. **Right-size the route:** Before starting work, classify the request into one of four tracks and confirm with the user:
   * **Trivial:** Low-risk obvious edit -> edit and verify directly.
   * **One Session:** Single coherent unit (under ~500 changed lines) -> write a build plan, implement, review, and walkthrough.
   * **Epic-Sized:** One cohesive deployable capability -> write epic spec, slice into end-to-end stories, build one story per fresh session, then run a retrospective.
   * **Project-Sized:** Multi-epic initiative -> establish `arch-spine.md` and shared contracts first, then slice into epics.
4. **One story per build session:** Keep build sessions scoped to one end-to-end verifiable story (~500 lines max). If a story splits into two independent goals, defer the second goal to `.specs/backlog/deferred-work.md`.
5. **Stop at built:** Mark completed build plans as `BUILT` and provide a structured walkthrough of changed files, execution flow, and test results. Only the user marks a story `DONE`.

---

## Directory contract (`.specs/`)

```text
.specs/
├── project-context.md                 # Analyst baseline: architecture, deployment, runbook, tests
├── domain-rules.md                     # Code-grounded business rules and confirmation gaps
├── brainstorms/
│   └── <topic-slug>.md                # Stage 1 exploratory sessions, system comparisons, open questions
├── backlog/
│   ├── tickets.toml                   # Master board: initiatives, epics, stories, statuses, dependencies
│   └── deferred-work.md               # Out-of-scope or split goals deferred from build sessions
└── initiative-<slug>/
    ├── initiative-<slug>.md           # Requirements (R1, R2...), Constraints (C1...), Boundaries, Done when
    ├── arch-spine.md                  # Architect technical design and external system comparisons
    └── epic-<slug>/
        ├── epic-<slug>.md             # Cohesive deployable capability spec
        ├── tickets.toml               # Stories in build order (with `after` dependencies and `hitl` flags)
        └── story-<slug>-plan.md       # Developer build plan, changed files walkthrough, and test results
```

---

## Role skills and stages

Switch explicitly into the role matching the user's request:

### Stage 1: Clarify (`Analyst`)
* **Codebase audit (`deep-recon`):**
  * **Trigger:** Existing undocumented codebase or outdated `.specs/project-context.md`.
  * **Action (Read-only on source code):**
    * Inspect repository layout, deployment manifests, runtime entry points, and unit/integration test suites.
    * Write or update `.specs/project-context.md` covering system flow, how to run and deploy, and how tests work.
    * Produce a concise brief stating why to build, what must not change, and what is out of scope.
* **Brainstorming protocol (`brainstorming`):**
  * **Trigger:** User asks to brainstorm, explore a raw idea, or evaluate multiple directions before committing to a spec.
  * **Action (Read-only on source code):**
    1. **Context check:** Read `.specs/project-context.md` first so ideas respect existing system constraints and deployment architecture.
    2. **Divergent exploration:** Generate 3 to 4 distinct approaches or architectural angles rather than a single default answer. Benchmark each option against external systems or established patterns, highlighting trade-offs in complexity, latency, fault tolerance, and maintenance.
    3. **Socratic questioning:** Ask 3 to 5 targeted, high-leverage questions to uncover hidden constraints, edge cases, and non-goals (`Boundaries`). Tag any unconfirmed premises with `[ASSUMPTION]`.
    4. **Artifact capture:** Save the structured brainstorm log to `.specs/brainstorms/<topic-slug>.md` with problem framing, explored options, external system comparisons, open questions, `[ASSUMPTION]` list, and a recommended direction pending user sign-off.
    5. **Gate check:** Do NOT create `tickets.toml` entries or modify source code during a brainstorm. Only promote a brainstorm to Stage 2 (`Plan`) once the user selects a direction.

### Stage 2: Plan (`Product Manager`, `Architect`, `Product Owner`, `UX Designer`)
* **Trigger:** Clear idea or approved brainstorm needing requirements, system comparison, UX strategy, or slicing into epics and stories.
* **Action (Read-only on source code):**
  * **`Architect`:** Write `arch-spine.md`. Always benchmark the proposed design against at least two external systems or reference architectures (comparing latency, fault tolerance, complexity, and operational trade-offs) before recommending an approach.
  * **`Product Manager`:** Write the initiative or PRD defining measurable goals, `Requirements` (`R1`, `R2`...), and `Constraints` (`C1`, `C2`...), citing the source brainstorm or audit.
  * **`UX Designer`:** Define user flows, UI audits, and interface contracts when user-facing components are involved.
  * **`Product Owner`:** Slice the initiative into deployable epics and end-to-end verifiable stories in `.specs/backlog/tickets.toml` and `epic-<slug>/tickets.toml`, linking `R1`/`C1` IDs and marking dependencies (`after`) or human-in-the-loop steps (`hitl`).
  * **Party Mode (`party-mode`):** When asked to debate or stress-test a draft, simulate a structured critique between the `Analyst`, `Architect`, `Product Owner`, and `Developer` to surface edge cases and `[ASSUMPTION]` risks before locking the spec.

### Stage 3: Build and verify (`Developer` + `Tester`)
- **Trigger:** An approved story from `tickets.toml` (`build`, `code-review`, `walkthrough`).
- **Action:**
  - **`Developer` (Main session / `gpt-6.2-sol` at `medium`):**
    1. Read `.specs/project-context.md`, `arch-spine.md`, and the target story entry first.
    2. Write `story-<slug>-plan.md` outlining exact files to modify, interface changes, and unit or end-to-end test cases.
    3. Implement the application code changes cleanly against every `R1` requirement and `C1` constraint.
    4. Delegate unit/integration test writing, fixtures, migrations, and linting to the `tester` subagent.
  - **`Tester` (Subagent / `gpt-6-luna` at `high`):**
    1. Write and update unit/integration tests (`pytest`, `Vitest`), test fixtures, and repetitive boilerplate or migrations scoped to the story.
    2. Run the project's linters and type checks (`ruff`, `eslint`, `tsc`) alongside the test suite.
    3. Fix any lint errors or failing tests within the test/fixture scope, or report exact failure logs back to `Developer` if application code needs adjustment.
    4. Return concise pass/fail command evidence without modifying `.specs/` board statuses.
  - **Completion (`Developer`):**
    - Perform a final self-code-review checking every `R1` requirement, `C1` constraint, and `Tester` verification result.
    - Mark the plan as `BUILT` and output a clear walkthrough explaining every modified file, how the new flow operates, and test/linter verification proof.
  - **Targeted Verification Only:** Agents (`Developer` and `tester`) must run ONLY ticket-specific unit/integration test files (`pytest <target_test_file> -q --tb=short`) and file-scoped linting (`ruff check <changed_files>`). Never run full test suites (300+ tests) or repo-wide lint sweeps inside an agent session.

### Stage 4: Learn and adjust (`Product Owner` and `Developer` - Retrospective)
* **Trigger:** All stories in an epic are `DONE`, or mid-flight course correction (`retrospective`).
* **Action:** Review what worked, what drifted from `arch-spine.md`, update `.specs/project-context.md` with new architectural decisions, and close the epic.

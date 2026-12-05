# Bilingual domain documentation initiative

Status: APPROVED as a migration of [bilingual domain documentation proposal](../bilingual-domain-docs.md). The original remains the detailed source reference.

## Requirements

- **R1** (source: proposal scope): Explain every domain aggregate, entity, value object, enum, event, and public attribute in Spanish and English, including inherited and computed fields.
- **R2** (source: proposal delivery plan): Detect model/attribute omissions with generation and CI drift or coverage checks, supported by manual editorial review.
- **R3** (source: proposal delivery plan): Publish navigable `es` and `en` references with correct links, language metadata, and source links.
- **R4** (source: proposal open choices): Separate domain reference from API schemas and Mongo persistence models in the older mixed reference.

## Constraints

- **C1** (source: proposal): Preserve code identifiers and matching anchors across languages; label required/default/computed status, units, validation, and enum values.
- **C2** (source: proposal): Treat repository interfaces, exceptions, persistence documents, and API DTOs as distinct categories from domain models.
- **C3** (source: proposal): Use generated inventories as omission detectors, not as a substitute for human-written invariant and lifecycle explanations.
- **C4** (source: AGENTS.md): Only the user marks a built story DONE.

## Boundaries

Translation of all existing English architecture pages, and full API/Mongo model documentation, are not automatically included. Default public language and exact Zensical deployment form remain open choices in the source proposal.

## Done when

Both languages cover the complete executable domain with editorially reviewed meanings, relationships, invariants, lifecycle, links, and source references; builds and navigation work; CI catches omissions; the old mixed reference is clearly scoped; and the user marks stories DONE.

## Planning gate

An architect-owned `arch-spine.md` is pending for any publishing architecture change, including a two-build language deployment.

## Epics and stories

Statuses and HITL flags follow the master backlog and the matching epic boards.

### Bilingual domain reference

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| DOC-01 | Generate bilingual field inventory | Generates Spanish and English field inventories and checks documentation drift in CI. | DONE | No |
| DOC-02 | Editorial meanings and invariants | Adds reviewed meanings, lifecycle rules, units, and invariants in both languages. | DEFERRED | Yes |
| DOC-03 | Relationship diagrams and source links | Adds accurate relationship diagrams and links to the source for each domain. | DEFERRED | Yes |
| DOC-04 | Separate older mixed reference | Separates the older mixed model reference from the domain, API, and database references. | DEFERRED | Yes |

### Bilingual documentation publication

| ID | Story | What it does | Status | HITL |
| --- | --- | --- | --- | --- |
| DOC-05 | Bilingual publication architecture decision | Decides how both languages will be published and which language opens by default. | DEFERRED | Yes |
| DOC-06 | Language navigation and link verification | Adds language navigation and checks that source and cross-language links work. | DEFERRED | Yes |
| DOC-07 | Coverage and dual-build CI gate | Makes CI catch missing field coverage and broken builds or links in both languages. | DEFERRED | No |

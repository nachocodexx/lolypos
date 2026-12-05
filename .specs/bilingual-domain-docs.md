# Bilingual Zensical domain reference proposal

> Archived source reference. Active status and story criteria live in the [bilingual docs initiative](initiative-bilingual-docs/initiative-bilingual-docs.md) and [master board](backlog/tickets.toml).

Status: first implementation. `deploy/generate-domain-reference.py` creates bilingual field inventories in `docs/es/domain/reference.md` and `docs/en/domain/reference.md`; CI checks for drift. The generated text includes meaning and initial/default status for each discovered public field, inherited field, property, and enum value. Editorial review of model invariants, relationship diagrams, and source links remains open. The existing `docs/models/reference.md` still mixes persisted documents, shared types, and API schemas.

## Scope and format

Document the executable domain in `lolypos/src/lolypos/contexts/*/domain/` and `lolypos/src/lolypos/shared/domain/`: aggregates, entities, value objects, enums, and domain events. Cover identity, store, catalog, inventory, shift, sale, promotion, expense, and customer. Treat repository interfaces, exception classes, persistence documents, and API DTOs as separate reference categories; link to them where relevant, but do not confuse them with domain models.

Use one page per context per language under `docs/es/domain/` and `docs/en/domain/`, with the same class and attribute anchors. Each model gets: purpose, relationships, source link, invariants, lifecycle, and a table for **every declared and inherited public attribute**. Each attribute row records code name, type, meaning in the page language, required/default/computed status, units or allowed values, and validation. Enumerate enum values and event payload attributes as well. State when an attribute is a computed property versus persisted field. Keep code identifiers identical across both languages.

## Delivery plan

1. Inventory domain classes and attributes from source with a small AST-based coverage report. Review dynamic attributes set in `__init__`, dataclass fields, inherited IDs/timestamps, and computed properties manually. Capture class and attribute counts by context; treat the report as an omission detector, not prose generation.
2. Write the Spanish reference first, then the equivalent English pages. Start with inventory and catalog because they explain reorder point and variants; continue through sale and remaining contexts. Link current conceptual pages as introductions and retire duplicate tables only after the new reference is complete.
3. Configure Zensical for two language builds with canonical `es` and `en` routes and a language selector, or use bilingual pages if a single build proves simpler for the existing deployment. Zensical's theme language is canonical for one project, so separate builds/configs are the likely route for proper `lang` metadata. Adjust the GitHub Pages workflow to publish both paths and verify links and navigation.
4. Add a CI coverage check that fails when a domain class or public attribute has no entry in either language; run both Zensical builds and a link check. Review the text manually when domain rules change. Keep API/document-schema reference separate and clearly labeled.

## Acceptance criteria

- Every domain model and public attribute has Spanish and English explanations, including inherited fields, computed properties, enum values, and event payloads.
- Both language sites build and publish with working cross-language navigation and source links.
- The reference matches current code and new domain attributes cannot silently enter without documentation.

## Open choices

- Confirm whether the request also includes API request/response schemas and Mongo document models; those are currently mixed into `docs/models/reference.md` and would be a separate, larger pass.
- Choose default public language (`es` proposed) and whether older English architecture pages remain as-is until translated.

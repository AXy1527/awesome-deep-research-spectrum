# Maintaining the collection

[Home](../README.md) · [Contributing](../CONTRIBUTING.md)

## Files and responsibilities

| Path | Purpose |
| --- | --- |
| `README.md` | English entry point, spectrum, selected systems, and citation |
| `README.zh-CN.md` | Chinese introduction and navigation |
| `data/papers.json` | Single source of truth for catalog entries |
| `docs/catalog.md` | Generated complete catalog, one section per entry |
| `docs/capabilities.md` | Generated capability index |
| `docs/optimization.md` | Generated optimization index |
| `docs/evaluation.md` | Generated benchmark index and evaluation guidance |
| `docs/taxonomy.md` | Assignment rules and boundary cases |
| `docs/research-directions.md` | Research questions and possible evaluation targets |
| `scripts/build_catalog.py` | Regenerates catalog pages and marked README sections |
| `scripts/validate.py` | Validates metadata, generated content, and local links |
| `scripts/check_links.py` | Optional online URL accessibility check |
| `CITATION.cff`, `citation.bib` | Citation information for the survey |
| `.github/` | Issue templates, pull-request template, and validation workflow |

## Normal update

Edit the JSON record, then run:

```sh
python3 scripts/build_catalog.py
python3 scripts/validate.py
```

Do not edit generated catalog pages directly. The script rewrites only its own generated pages and the `SYSTEMS`/`STATS` blocks in the README. Other README text remains editable.

## Link verification

```sh
python3 scripts/check_links.py --output link-report.json
```

This command makes public HTTP requests to the paper and repository URLs in the catalog. It does not send file contents or credentials. It records HTTP status and redirects. HTTP success alone does not verify that a page describes the correct paper, so confirm titles and official repository ownership before updating verification dates. A blocked or rate-limited request is not proof that a resource no longer exists.

Keep verification dates tied to real checks. The initial entries were checked on 2026-12-05. Later edits should update the affected records rather than changing dates for the entire collection.

## Publishing and releases

The directory is a standalone Git project. Repository content consists of public bibliographic metadata, original summaries, an original diagram, and maintenance files. Manuscript proofs, correspondence, local review artifacts, and unfinished slides are not part of the project.

Before a release, regenerate pages, run validation, review the rendered README, and describe changes in [the changelog](../CHANGELOG.md). Keep the paper's citation year and publication status aligned with publisher metadata when final volume and pagination become available.

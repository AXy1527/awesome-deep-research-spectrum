# Maintaining the collection

[Home](../README.md) · [Contributing](../CONTRIBUTING.md)

## Files and responsibilities

| Path | Purpose |
| --- | --- |
| `README.md` | Standalone overview of all survey chapters, Figure 1, complete level-group lists, and citation |
| `README.zh-CN.md` | Chinese introduction and navigation |
| `data/papers.json` | Single source of truth for catalog entries |
| `data/guides.json` | Complete level-group families, homepage explanations, related methods, and benchmark associations |
| `content/*.md` | Editable explanations and comparison guidance rendered into the chapter pages |
| `docs/levels.md`, `docs/level-*.md` | Generated complete system lists and detailed level guides |
| `docs/catalog.md` | Generated complete catalog, one section per entry |
| `docs/capabilities.md` | Generated capability index |
| `docs/optimization.md` | Generated optimization index |
| `docs/evaluation.md` | Generated benchmark index and evaluation guidance |
| `docs/taxonomy.md` | Assignment rules and boundary cases |
| `docs/research-directions.md` | Research questions and possible evaluation targets |
| `docs/system-design.md` | Component interfaces, experimental comparisons, and reporting practices |
| `docs/reading-paths.md` | Curated chapter-by-chapter routes beyond the survey |
| `docs/updates.md` | Generated additions, with extended reading and survey backfills distinguished |
| `docs/figures.md` | Figure gallery, reading notes, and source-version caveats |
| `assets/paper/` | Unmodified standalone figure PDFs, previews, attribution, and checksums |
| `scripts/build_assets.py` | Regenerates the overview SVG and optionally imports standalone figure PDFs |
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

Do not edit generated catalog pages directly. Edit method descriptions in `data/papers.json`, family assignments in `data/guides.json`, and chapter explanations in `content/*.md`. Fragment links are relative to their rendered destination in `docs/`. Every system assigned to a level group must appear in that group's families exactly once; validation checks this to prevent silent omissions.

The script rewrites its generated pages and the `SYSTEMS`/`STATS` blocks in the README. The `SYSTEMS` block contains the overview table, each level's `homepage_intro` and `homepage_distinction` from `data/guides.json`, and all indexed systems organized by their existing method families. Extended entries carry a dagger marker on the homepage. Detailed individual descriptions remain in the level guides. Other README text remains editable.

Keep the homepage independently readable: it covers the survey's motivation, spectrum, four capabilities and their composition, optimization, datasets/environments/evaluation, challenges, future directions, and conclusions. Chapter links expand those explanations rather than replacing them. Validation enforces Figure 1 as the homepage's only main artwork; Figures 2–5 appear in their corresponding capability sections.

## Figure assets

The source PDFs are standalone author figures, not crops from a manuscript page. Their selected source filenames and SHA-256 checksums are in `assets/paper/manifest.json`. To reproduce the figure copies and complete-page PNG previews:

```sh
python3 -m pip install pymupdf
python3 scripts/build_assets.py --figure-source /path/to/figs-t
```

Running `python3 scripts/build_assets.py` without a source directory only regenerates the editable overview SVG; that path uses the standard library. PyMuPDF is only needed for figure rendering, not catalog validation or CI. Inspect previews and SVG typography after changes. Do not silently replace supplied artwork with a redrawn figure; retain provenance and the separate asset license.

## Link verification

```sh
python3 scripts/check_links.py --output link-report.json
```

This command makes public HTTP requests to the paper and repository URLs in the catalog. It does not send file contents or credentials. It records HTTP status and redirects. HTTP success alone does not verify that a page describes the correct paper, so confirm titles and official repository ownership before updating verification dates. A blocked or rate-limited request is not proof that a resource no longer exists.

Keep verification dates tied to real checks. The initial entries were checked on 2026-12-05. Later edits should update the affected records rather than changing dates for the entire collection.

## Publishing and releases

The directory is a standalone Git project. Repository content consists of public bibliographic metadata, original summaries, an original diagram, author-supplied figure assets with separate attribution, and maintenance files. Manuscript proofs, correspondence, local review artifacts, and unfinished slides are not part of the project.

Before a release, regenerate pages, run validation, review the rendered README, and describe changes in [the changelog](../CHANGELOG.md). Keep the paper's citation year and publication status aligned with publisher metadata when final volume and pagination become available.

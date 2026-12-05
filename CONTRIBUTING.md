# Contributing

Thank you for helping maintain this collection. Contributions may add a paper, link an official implementation, correct metadata, revise a classification with evidence, or improve the reading guides.

## Inclusion criteria

- The work should materially concern retrieval, research-oriented agents, a relevant capability, an optimization method, or an evaluation resource.
- Provide a primary source: a paper, proceedings page, author project page, or official technical report. Identify product announcements as such.
- Explain the mechanism, its contribution, and its relevance in two or three specific sentences. Distinguish the evaluated outcome from a stronger claim the paper does not establish. Avoid promotional rankings and unsupported claims of state of the art.
- Use one entry per work. Update the existing entry for venue versions, renamed preprints, or repository moves.
- Assign a system level only when its output, planning horizon, and control mechanism are sufficiently documented. Components and benchmarks need not receive a level.
- Link an implementation only when its connection to the paper is supported by the authors' paper, project page, or repository. Do not infer that no code exists from an empty field.

## Add or update a record

1. Edit `data/papers.json`. Every record requires a unique lowercase `id`, `name`, full `title`, `year`, `paper_url`, `group`, `tags`, and a concise `summary`.
2. Use one group: `l0`, `l1`, `boundary`, `l2`, `l3`, `l4`, `capabilities`, `optimization`, `benchmarks`, or `surveys`.
3. For an addition beyond the published survey, set `origin` to `community-update` and `survey_location` to an empty string. This includes relevant older work as well as later publications. For a survey reference omitted from the first repository release, retain `origin: survey` and supply its actual location. Add the real `added_on` date (`YYYY-MM-DD`) to appear in the updates page.
4. Supply a `level` explanation for complete systems. Use an empty string for components and benchmarks. For uncertain systems, explain what is observable without asserting learned control.
5. Set `link_status` to `unverified` and `verified_on` to `null` until you have actually checked the primary URL. After checking it, use `verified` and the real ISO date. `code_verified_on` records the repository check separately; it is `null` when no repository is listed.
6. If a linked preprint has been renamed, keep the cited title where appropriate and record the new title in `current_title` with a short `metadata_note`.
7. For a level-group entry, add its ID to the appropriate method family in `data/guides.json`. Each group includes every indexed system exactly once. Add related methods and benchmarks to a guide when their association is useful; this does not assign them a standalone level.
8. Edit chapter explanations in `content/*.md` rather than generated pages. Run the generation and validation commands below. Include changed data, editorial fragments, and generated Markdown in the same pull request.

Optional `reading_sections` values (for example, `["3.4", "5"]`) map an added work to relevant survey chapters without claiming it was cited there. If `year` is the first preprint-posting year, record `year_basis: preprint-first-posted`; do not imply it is the venue publication year.

```sh
python3 scripts/build_catalog.py
python3 scripts/validate.py
```

The scripts use only the Python standard library. CI validates the data, generated files, and local links without depending on live external websites. Optional online checks can be run with `python3 scripts/check_links.py`.

## Useful tags

- Capabilities: `planning`, `acquisition`, `memory`, `synthesis`, `multimodal`.
- Optimization: `data`, `sft`, `rl`, `distillation`, `inference`, `context`.
- Evaluation: `evaluation` plus `answer`, `search`, `report`, `discovery`, `cross-spectrum`, `planning`, `memory`, `multimodal`, or `safety`.

Multiple tags are encouraged when supported; do not duplicate the paper in the JSON file to appear in another index. A tag indicates relevance, not a claim that the paper solves the whole capability.

## Classification corrections

Please give the existing label, proposed label, and the exact section, algorithm, released configuration, or trace supporting the change. Distinguish prompted control from learned policy, and report an authored workflow explicitly at L3/L4. See [the taxonomy guide](docs/taxonomy.md).

Do not submit benchmark scores as a cross-system ranking without matched protocols. Corrections to a title, URL, year, or classification should preserve the original work's identity and attribution.

## Rights and attribution

Contribute original descriptions and factual metadata. Link to papers and figures instead of copying material without permission. Your original contribution is submitted under this repository's MIT license; linked third-party materials retain their own terms. Author-supplied survey figures already included in `assets/paper/` are an explicit exception to MIT; preserve their [notice](assets/paper/NOTICE.md) and provenance.

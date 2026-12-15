# Changelog

## 3.7.0 (2026-12-16): Full-Corpus `P0–P3` PNN Forensic Expansion, Fig. 1 3D Doubling & Companion Craft Refresh

**Contents**
- Expanded copyright-safe PNN forensic layer (`references/forensics_v2/`) to **2,513 published PNN / optical computing papers** (`P0`: 428, `P1`: 874, `P2`: 506, `P3`: 705; `+39%` over v3.6.0) using Gemini 4 Frontier (`P0–P2` primary) + calibrated local `Qwen4-35B-A3B` (`P3` & Fig. 1 completion).
- Expanded four-tier structured parameter records to **43,628** (`26,385` `measured`, `9,559` `simulated`, `4,513` `derived_from_measured`, `3,171` `projected`), **12,707 experimental-boundary caveats**, and **7,633 referee attack vectors**.
- Nearly doubled Fig. 1 visual craft audits to **2,515** (`+93%`) and more than doubled structured 3D CAD rendering recipes to **937** (`+140%`; zero images or verbatim captions).
- Updated companion skills (`pnn-t1t2-figure-color`, `pnn-t1t2-figure-caption`, `low-aigc-nondefensive-writing`, `sci-tech-naming`) with pixel-calibrated Morandi palettes (`median C* = 14–26`, monochrome text discipline) and 9,100-paper caption, stylometry, and acronym-collision benchmarks.

## 3.6.0 (2026-12-08): Gemini 4 Carbon Forensic Layer (`references/forensics_v2/`)

**Contents**
- Expanded PNN coverage to **1,808 published PNN / optical computing papers** (`P0` flagship *Nature*/*Science*/*Nature* subjournals, `P1` *Nat. Commun.*/*Sci. Adv.*/*Optica*/*LSA*/*PRL*/*PRX*, and top `P2` journals) with copyright-safe structured metadata (`references/forensics_v2/pnn_papers_forensics_v2.jsonl.gz`).
- Added **34,111 four-tier structured parameter records** (`references/forensics_v2/pnn_parameters_v2.jsonl.gz`) separating `measured` (19,729), `simulated` (7,900), `derived_from_measured` (3,714), and `projected` (2,768) values with conditions, page numbers, and DOIs (no verbatim paper text).
- Added **10,541 experimental-boundary caveats**, **5,424 referee attack vectors**, and **1,303 flagship Fig. 1 visual craft audits** including **390 structured 3D CAD rendering recipes** (`references/forensics_v2/pnn_fig1_craft_v2.jsonl.gz`, no images or verbatim captions).
- Added standalone zero-dependency CLI `scripts/pnn_forensics_v2.py` (`stats`, `paper`, `param`, `attack`, `fig3d`, `traps`) and summary digest `references/forensics_v2_summary.md`.

## 3.5.0 (2026-11-20): 15 dedicated T1/T2 writing, figure & rebuttal companion skills
- Added 15 standalone actionable companion skills under `skills/` (strictly calibrated on T1/T2 research articles with `2.0x` native-English weighting, zero verbatim paper/review text).

## 3.4.1 (2026-11-16): first public release

**Contents**
- 10,087 device and system parameter records in 19 classes from 1,133 published papers. Each gives the value, number and unit, status (measured, simulated or predicted), material, device, conditions, page and section. No text from the papers is included.
- Tables computed from the records by fixed rules (`references/derived/`): a device parameter atlas, a materials atlas, coverage counts and a benchmark accuracy ledger.
- SOTA ledgers for 11 platforms × 7 metrics, with measured and projected values kept apart.
- Rules for writing, figures, journal choice, reviewer concerns and responses, materials, novelty positioning and idea generation (`SKILL.md` and `references/`).
- A 13-command toolkit that needs only Python 3.8 or later and its standard library.

**Fixed before release**
- The `description` in `SKILL.md` no longer contains an unquoted ": ", so agents that read the frontmatter with a standard YAML parser can load the skill. §0 now says that paths are relative to the skill folder.
- `lit-search --author` / `--group` and the exclusion lists of `reviewer-finder` ignore accents (`Ozcan` finds `Özcan`).
- The SOTA ledger parser no longer splits a cell at an escaped pipe (`\|`).
- `reviewer-finder` lists the leading groups for a platform from `references/global_groups.md`.

**Checks**
- Frontmatter parsed by PyYAML, js-yaml and Ruby, and checked against the Agent Skills specification.
- The 11 toolkit outputs pasted in the documentation match the program.
- Toolkit output is identical under Python 3.8 and 3.13, apart from the layout of `--help`.

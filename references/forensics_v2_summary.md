# PNN Forensic Parameter, Referee-Attack & Fig. 1 3D Craft Layer (v3.7.0)

> **Copyright & provenance notice:** Compiled from published photonic neural network / optical computing articles (`P0` flagship *Nature*/*Science*/*Nature* subjournals, `P1` *Nat. Commun.*/*Sci. Adv.*/*Optica*/*LSA*/*PRL*/*PRX*, `P2` Wiley/ACS/Optica/IEEE, and `P3` long-tail photonics) using structured Gemini 4 Frontier (`P0–P2` primary) + calibrated local `Qwen4-35B-A3B` (`P3` & Fig. 1 completion) forensic extraction (December 2026). **No verbatim prose, full text, captions, or images from published papers or peer-review files are distributed.** Every record gives structured factual values, units, status classification, conditions, page number, and DOI so users can verify against the original paper.

## 1. Corpus Coverage & Four-Tier Measurement Integrity Audit

- **Published PNN papers audited:** **`2,298`** (`P0`: `428`, `P1`: `741`, `P2`: `460`, `P3`: `669`)
- **Structured parameter records:** **`42,155`** (strictly separated into 4 physical-evidence tiers):
  - `measured` (directly measured in stated configuration): **`23,476`** (`55.7%`)
  - `simulated` (FDTD / FEM / CMT / software emulation): **`10,594`** (`25.1%`)
  - `derived_from_measured` (calculated by multiplying separately measured specs, e.g., unit-cell footprint × isolated modulation rate × WDM count): **`4,617`** (`11.0%`)
  - `projected` (future platform migration / array-scale extrapolation): **`3,468`** (`8.2%`)
- **Experimental-boundary caveats cataloged:** **`13,251`** (off-chip lasers/EDFAs/modulators/PDs, coupling loss, digital post-processing/ReLU/FC layers, conceptual-vs-actual chip discrepancies)
- **Structured referee attack vectors cataloged:** **`6,896`** (3 concrete kill-shot review angles per paper)
- **Flagship Fig. 1 visual craft audits:** **`2,298`** figures, including **`837` structured 3D CAD/rendering recipes** (`77.7%` studio light/white ground vs `22.3%` dark-field; `89.0%` full-body 3/4 isometric/perspective vs `11.0%` cutaway/cross-section)

## 2. Top Photonic Platforms Audited

| Primary Platform | Papers Audited |
| :--- | ---: |
| Silicon-on-insulator (SOI) | 12 |
| Silicon-on-Insulator (SOI) | 6 |
| Silicon-on-insulator (SOI, 220 nm Si / 2 um BOX) | 2 |
| Silicon-on-insulator (SOI) silicon photonics (AMF Singapore foundry via CMC Microsystems) | 2 |
| Intrinsically stretchable organic-perovskite heterojunction phototransistor (ISNVaT) on SEBS elastomer | 2 |
| 2D van der Waals floating-gate phototransistor (MoS2/h-BN/WTe2/h-BN on SiO2/p-Si) | 2 |
| Thin-film lithium niobate (TFLN) | 2 |
| Silicon nitride (SiN) planar slab and channel waveguides on conductive boron-doped silicon substrate | 1 |
| Thin-film lithium niobate on insulator (TFLN, X-cut MgO-doped LN on SiO2/LN substrate) | 1 |
| Silicon nitride (Si3N4) on silicon dioxide (SiO2) on silicon | 1 |
| Silicon nitride (Si3N4) on silicon dioxide (SiO2) on silicon wafer | 1 |
| Free-space multimode Fabry-Pérot optical cavity with optical-tweezer-trapped ultracold atomic Bose-Einstein condensates (BECs) | 1 |

## 3. Standalone Zero-Dependency Query CLI (`scripts/pnn_forensics_v2.py`)

All compressed JSONL tables live under `references/forensics_v2/` (Python 3.8+ standard library only, zero external packages, zero hardcoded paths):

```bash
python scripts/pnn_forensics_v2.py stats
python scripts/pnn_forensics_v2.py paper "diffractive silicon" --limit 10
python scripts/pnn_forensics_v2.py param "TOPS/W" --status measured --limit 15
python scripts/pnn_forensics_v2.py param "TOPS/W" --status derived_from_measured --limit 10
python scripts/pnn_forensics_v2.py attack "thermal crosstalk" --limit 10
python scripts/pnn_forensics_v2.py fig3d "microring" --limit 10
python scripts/pnn_forensics_v2.py traps "not used here" --limit 10
```

## 4. Bundled Data Files (`references/forensics_v2/`)

- `pnn_papers_forensics_v2.jsonl.gz` (`8.31 MB`): `2,298` paper-level forensic cards (platform, experimental reality audit, off-chip & digital steps, scaling bottlenecks, strengths, referee attack vectors, DOI).
- `pnn_parameters_v2.jsonl.gz` (`3.90 MB`): `42,155` structured parameter records with 4-tier evidence status, conditions, page numbers, and DOIs (no verbatim paper text).
- `pnn_fig1_craft_v2.jsonl.gz` (`2.07 MB`): `2,298` Fig. 1 layout & color audits including `837` reproducible 3D camera/lighting/material-HEX recipes (no images or verbatim captions).

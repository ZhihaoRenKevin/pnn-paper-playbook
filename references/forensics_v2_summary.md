# PNN Forensic Parameter, Referee-Attack & Fig. 1 3D Craft Layer (v3.6.0)

> **Copyright & provenance notice:** Compiled from published photonic neural network / optical computing articles (`P0` flagship *Nature*/*Science*/*Nature* subjournals, `P1` *Nat. Commun.*/*Sci. Adv.*/*Optica*/*LSA*/*PRL*/*PRX*, and top `P2` journals) using structured Gemini 4 forensic extraction (December 2026). **No verbatim prose, full text, captions, or images from published papers or peer-review files are distributed.** Every record gives structured factual values, units, status classification, conditions, page number, and DOI so users can verify against the original paper.

## 1. Corpus Coverage & Four-Tier Measurement Integrity Audit

- **Published PNN papers audited:** **`1,808`** (`P0`: `428`, `P1`: `874`, `P2`: `506`)
- **Structured parameter records:** **`34,111`** (strictly separated into 4 physical-evidence tiers):
  - `measured` (directly measured in stated configuration): **`19,729`** (`57.8%`)
  - `simulated` (FDTD / FEM / CMT / software emulation): **`7,900`** (`23.2%`)
  - `derived_from_measured` (calculated by multiplying separately measured specs, e.g., unit-cell footprint × isolated modulation rate × WDM count): **`3,714`** (`10.9%`)
  - `projected` (future platform migration / array-scale extrapolation): **`2,768`** (`8.1%`)
- **Experimental-boundary caveats cataloged:** **`10,541`** (off-chip lasers/EDFAs/modulators/PDs, coupling loss, digital post-processing/ReLU/FC layers, conceptual-vs-actual chip discrepancies)
- **Structured referee attack vectors cataloged:** **`5,424`** (3 concrete kill-shot review angles per paper)
- **Flagship Fig. 1 visual craft audits:** **`1,303`** figures, including **`390` structured 3D CAD/rendering recipes** (`75.1%` studio light/white ground vs `24.9%` dark-field; `89.2%` full-body 3/4 isometric/perspective vs `10.8%` cutaway/cross-section)

## 2. Top Photonic Platforms Audited

| Primary Platform | Papers Audited |
| :--- | ---: |
| Silicon-on-insulator (SOI) | 11 |
| Silicon-on-Insulator (SOI) | 5 |
| Silicon-on-insulator (SOI, 220 nm Si / 2 um BOX) | 2 |
| Silicon-on-insulator (SOI) silicon photonics (AMF Singapore foundry via CMC Microsystems) | 2 |
| Intrinsically stretchable organic-perovskite heterojunction phototransistor (ISNVaT) on SEBS elastomer | 2 |
| 2D van der Waals floating-gate phototransistor (MoS2/h-BN/WTe2/h-BN on SiO2/p-Si) | 2 |
| Silicon nitride (SiN) planar slab and channel waveguides on conductive boron-doped silicon substrate | 1 |
| Thin-film lithium niobate on insulator (TFLN, X-cut MgO-doped LN on SiO2/LN substrate) | 1 |
| Silicon nitride (Si3N4) on silicon dioxide (SiO2) on silicon | 1 |
| Silicon nitride (Si3N4) on silicon dioxide (SiO2) on silicon wafer | 1 |
| Free-space multimode Fabry-Pérot optical cavity with optical-tweezer-trapped ultracold atomic Bose-Einstein condensates (BECs) | 1 |
| 3D two-photon polymerized micro-diffractive layers on quartz/glass substrates in free space | 1 |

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

- `pnn_papers_forensics_v2.jsonl.gz` (`6.75 MB`): `1,808` paper-level forensic cards (platform, experimental reality audit, off-chip & digital steps, scaling bottlenecks, strengths, referee attack vectors, DOI).
- `pnn_parameters_v2.jsonl.gz` (`3.20 MB`): `34,111` structured parameter records with 4-tier evidence status, conditions, page numbers, and DOIs (no verbatim paper text).
- `pnn_fig1_craft_v2.jsonl.gz` (`0.98 MB`): `1,303` Fig. 1 layout & color audits including `390` reproducible 3D camera/lighting/material-HEX recipes (no images or verbatim captions).

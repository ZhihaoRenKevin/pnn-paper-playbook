# PNN Forensic Parameter, Referee-Attack & Fig. 1 3D Craft Layer (v3.7.0)

> **Copyright & provenance notice:** Compiled from published photonic neural network / optical computing articles (`P0` flagship *Nature*/*Science*/*Nature* subjournals, `P1` *Nat. Commun.*/*Sci. Adv.*/*Optica*/*LSA*/*PRL*/*PRX*, `P2` Wiley/ACS/Optica/IEEE, and `P3` long-tail photonics) using structured Gemini 4 Frontier (`P0–P2` primary) + calibrated local `Qwen4-35B-A3B` (`P3` & Fig. 1 completion) forensic extraction (December 2026). **No verbatim prose, full text, captions, or images from published papers or peer-review files are distributed.** Every record gives structured factual values, units, status classification, conditions, page number, and DOI so users can verify against the original paper.

## 1. Corpus Coverage & Four-Tier Measurement Integrity Audit

- **Published PNN papers audited:** **`2,513`** (`P0`: `428`, `P1`: `874`, `P2`: `506`, `P3`: `705`)
- **Structured parameter records:** **`43,628`** (strictly separated into 4 physical-evidence tiers):
  - `measured` (directly measured in stated configuration): **`26,385`** (`60.5%`)
  - `simulated` (FDTD / FEM / CMT / software emulation): **`9,559`** (`21.9%`)
  - `derived_from_measured` (calculated by multiplying separately measured specs, e.g., unit-cell footprint × isolated modulation rate × WDM count): **`4,513`** (`10.3%`)
  - `projected` (future platform migration / array-scale extrapolation): **`3,171`** (`7.3%`)
- **Experimental-boundary caveats cataloged:** **`12,707`** (off-chip lasers/EDFAs/modulators/PDs, coupling loss, digital post-processing/ReLU/FC layers, conceptual-vs-actual chip discrepancies)
- **Structured referee attack vectors cataloged:** **`7,633`** (3 concrete kill-shot review angles per paper)
- **Flagship Fig. 1 visual craft audits:** **`2,515`** figures, including **`937` structured 3D CAD/rendering recipes** (`89.3%` studio light/white ground vs `10.7%` dark-field; `91.6%` full-body 3/4 isometric/perspective vs `8.4%` cutaway/cross-section)

## 2. Top Photonic Platforms Audited

| Primary Platform | Papers Audited |
| :--- | ---: |
| Silicon-on-insulator (SOI) | 30 |
| Silicon-on-Insulator (SOI) | 17 |
| silicon_photonics | 6 |
| free-space optics with spatial light modulator | 4 |
| silicon photonics | 4 |
| thin-film lithium niobate (TFLN) | 4 |
| free-space optics with spatial light modulator (SLM) | 3 |
| Silicon photonics | 3 |
| Silicon-on-insulator (SOI, 220 nm Si / 2 um BOX) | 2 |
| Silicon-on-insulator (SOI) silicon photonics (AMF Singapore foundry via CMC Microsystems) | 2 |
| Intrinsically stretchable organic-perovskite heterojunction phototransistor (ISNVaT) on SEBS elastomer | 2 |
| 2D van der Waals floating-gate phototransistor (MoS2/h-BN/WTe2/h-BN on SiO2/p-Si) | 2 |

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

- `pnn_papers_forensics_v2.jsonl.gz` (`7.51 MB`): `2,513` paper-level forensic cards (platform, experimental reality audit, off-chip & digital steps, scaling bottlenecks, strengths, referee attack vectors, DOI).
- `pnn_parameters_v2.jsonl.gz` (`3.76 MB`): `43,628` structured parameter records with 4-tier evidence status, conditions, page numbers, and DOIs (no verbatim paper text).
- `pnn_fig1_craft_v2.jsonl.gz` (`1.66 MB`): `2,515` Fig. 1 layout & color audits including `937` reproducible 3D camera/lighting/material-HEX recipes (no images or verbatim captions).

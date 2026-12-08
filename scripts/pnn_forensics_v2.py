#!/usr/bin/env python3
"""
Standalone zero-dependency CLI for the PNN Paper Playbook v3.6.0 Forensic Layer.
Reads copyright-safe structured metadata bundled under `references/forensics_v2/`:
  - pnn_papers_forensics_v2.jsonl.gz  (paper-level reality audits & referee attack vectors)
  - pnn_parameters_v2.jsonl.gz        (4-tier measured/derived/simulated/projected records)
  - pnn_fig1_craft_v2.jsonl.gz        (Fig. 1 layout & 3D CAD rendering recipes)

MIT License (c) 2026 Zhihao Ren. Python 3.8+ standard library only.
"""

import argparse
import collections
import gzip
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_ROOT / "references" / "forensics_v2"


def iter_jsonl_gz(filename: str):
    path = DATA_DIR / filename
    if not path.exists():
        print(f"ERROR: missing dataset file: {path}", file=sys.stderr)
        sys.exit(2)
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for ln in f:
            if ln.strip():
                yield json.loads(ln)


def match_terms(haystack: str, query: str) -> bool:
    if not query:
        return True
    low = haystack.lower()
    return all(tok in low for tok in query.lower().split())


def cmd_stats(_args):
    n_papers = 0
    tiers = collections.Counter()
    platforms = collections.Counter()
    n_caveats = 0
    n_attacks = 0
    for r in iter_jsonl_gz("pnn_papers_forensics_v2.jsonl.gz"):
        n_papers += 1
        tiers[r.get("tier", "")] += 1
        if r.get("primary_platform"):
            platforms[r["primary_platform"]] += 1
        n_caveats += len(r.get("caption_or_headline_caveats") or [])
        n_attacks += len(r.get("three_referee_attack_vectors") or [])

    n_params = 0
    statuses = collections.Counter()
    for p in iter_jsonl_gz("pnn_parameters_v2.jsonl.gz"):
        n_params += 1
        statuses[p.get("status", "unknown")] += 1

    n_figs = 0
    n_3d = 0
    for fg in iter_jsonl_gz("pnn_fig1_craft_v2.jsonl.gz"):
        n_figs += 1
        if fg.get("has_3d_render"):
            n_3d += 1

    print("PNN Paper Playbook v3.6.0 Forensic Layer Summary (Copyright-Safe Metadata)")
    print(f"  Published PNN Papers : {n_papers:,} ({dict(tiers)})")
    print(f"  Parameter Records    : {n_params:,}")
    for st in ("measured", "simulated", "derived_from_measured", "projected"):
        print(f"    - {st:<21s}: {statuses.get(st, 0):,}")
    print(f"  Experimental Caveats : {n_caveats:,}")
    print(f"  Referee Attack Angles: {n_attacks:,}")
    print(f"  Flagship Fig.1 Audits: {n_figs:,} (structured 3D CAD recipes: {n_3d:,})")
    print("  Top 5 Platforms:")
    for pl, cnt in platforms.most_common(5):
        print(f"    - {pl}: {cnt:,}")


def cmd_paper(args):
    q = " ".join(args.query).strip()
    shown = 0
    for r in iter_jsonl_gz("pnn_papers_forensics_v2.jsonl.gz"):
        blob = " ".join([
            r.get("paper_id", ""), r.get("title", ""), r.get("first_author", ""),
            r.get("journal", ""), str(r.get("year") or ""), r.get("doi", ""),
            r.get("primary_platform", ""), " ".join(r.get("active_materials") or []),
            r.get("key_innovation", ""), r.get("architecture_summary", ""),
        ])
        if not match_terms(blob, q):
            continue
        shown += 1
        print(f"[{r['paper_id']} | {r.get('tier','')}] {r.get('first_author','')} ({r.get('year','')}) | {r.get('journal','')} | DOI: {r.get('doi','')}")
        print(f"  Title   : {r.get('title','')}")
        print(f"  Platform: {r.get('primary_platform','')} | Materials: {', '.join(r.get('active_materials') or [])}")
        print(f"  Innovation: {r.get('key_innovation','')[:220]}")
        caveats = r.get("caption_or_headline_caveats") or []
        if caveats:
            print(f"  Caveat  : {caveats[0][:220]}")
        print()
        if shown >= args.limit:
            break
    if shown == 0:
        print(f"No papers matched: {q!r}")


def cmd_param(args):
    q = " ".join(args.query).strip()
    shown = 0
    print("| paper_id | author (year) | journal | status | param | value | unit | condition | page | doi |")
    print("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | ---: | :--- |")
    for p in iter_jsonl_gz("pnn_parameters_v2.jsonl.gz"):
        if args.status and p.get("status") != args.status:
            continue
        blob = " ".join([
            p.get("param", ""), p.get("value_text", ""), p.get("unit", ""),
            p.get("primary_platform", ""), p.get("device_scope", ""), p.get("condition", ""),
            p.get("first_author", ""), p.get("journal", ""),
        ])
        if not match_terms(blob, q):
            continue
        shown += 1
        cond = (p.get("condition") or "").replace("|", "/")[:90]
        val = (p.get("value_text") or "").replace("|", "/")[:45]
        print(
            f"| {p['paper_id']} | {p.get('first_author','')} ({p.get('year','')}) | {p.get('journal','')[:28]} | "
            f"{p.get('status','')} | {p.get('param','')[:36]} | {val} | {p.get('unit','')[:18]} | "
            f"{cond} | {p.get('page','')} | {p.get('doi','')} |"
        )
        if shown >= args.limit:
            break
    if shown == 0:
        print(f"No parameters matched: {q!r} (status={args.status})")


def cmd_attack(args):
    q = " ".join(args.query).strip()
    shown = 0
    for r in iter_jsonl_gz("pnn_papers_forensics_v2.jsonl.gz"):
        attacks = r.get("three_referee_attack_vectors") or []
        caveats = r.get("caption_or_headline_caveats") or []
        blob = " ".join([
            r.get("title", ""), r.get("primary_platform", ""),
            " ".join(attacks), " ".join(caveats),
            " ".join(r.get("fundamental_scaling_bottlenecks") or []),
        ])
        if not match_terms(blob, q):
            continue
        shown += 1
        print(f"[{r['paper_id']}] {r.get('first_author','')} ({r.get('year','')}, {r.get('journal','')}) | DOI: {r.get('doi','')}")
        for i, a in enumerate(attacks, 1):
            print(f"  Attack {i}: {a}")
        if r.get("reusable_benchmark_takeaway"):
            print(f"  Takeaway: {r['reusable_benchmark_takeaway']}")
        print()
        if shown >= args.limit:
            break
    if shown == 0:
        print(f"No referee attack vectors matched: {q!r}")


def cmd_fig3d(args):
    q = " ".join(args.query).strip()
    shown = 0
    for fg in iter_jsonl_gz("pnn_fig1_craft_v2.jsonl.gz"):
        if not fg.get("has_3d_render") or not fg.get("render_3d_recipe"):
            continue
        r3d = fg["render_3d_recipe"]
        mats_s = "; ".join(f"{m.get('component','')}: {m.get('material_finish','')} ({m.get('approx_hex','')})" for m in (r3d.get("material_color_map") or []))
        blob = " ".join([
            fg.get("first_author", ""), fg.get("journal", ""),
            fg.get("layout_architecture", ""), r3d.get("camera_rig", ""),
            r3d.get("geometry_and_proportions", ""), mats_s,
            fg.get("reusable_design_lesson", ""),
        ])
        if not match_terms(blob, q):
            continue
        shown += 1
        print(f"[{fg['paper_id']} | p{fg.get('page_num','')}] {fg.get('first_author','')} ({fg.get('year','')}, {fg.get('journal','')}) | DOI: {fg.get('doi','')}")
        print(f"  Panels   : {', '.join(fg.get('panel_letters') or [])} | Layout: {fg.get('layout_architecture','')[:160]}")
        print(f"  Camera   : {r3d.get('camera_rig','')}")
        print(f"  Lighting : {r3d.get('lighting_and_background','')}")
        print(f"  Materials: {mats_s[:240]}")
        print(f"  Lesson   : {fg.get('reusable_design_lesson','')[:200]}")
        print()
        if shown >= args.limit:
            break
    if shown == 0:
        print(f"No 3D recipes matched: {q!r}")


def cmd_traps(args):
    q = " ".join(args.query).strip()
    shown = 0
    for fg in iter_jsonl_gz("pnn_fig1_craft_v2.jsonl.gz"):
        traps = fg.get("caption_vs_visual_traps") or []
        if not traps:
            continue
        blob = " ".join([fg.get("first_author", ""), fg.get("journal", ""), " ".join(traps)])
        if not match_terms(blob, q):
            continue
        shown += 1
        print(f"[{fg['paper_id']} | p{fg.get('page_num','')}] {fg.get('first_author','')} ({fg.get('year','')}, {fg.get('journal','')}) | DOI: {fg.get('doi','')}")
        for t in traps:
            print(f"  Trap: {t}")
        print()
        if shown >= args.limit:
            break
    if shown == 0:
        print(f"No visual/caption traps matched: {q!r}")


def main():
    ap = argparse.ArgumentParser(description="PNN Paper Playbook v3.6.0 Forensic Layer CLI (copyright-safe metadata)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("stats", help="Show corpus, 4-tier parameter, and Fig.1 3D recipe counts")

    p_paper = sub.add_parser("paper", help="Search paper-level forensic reality audits")
    p_paper.add_argument("query", nargs="*")
    p_paper.add_argument("--limit", type=int, default=10)

    p_param = sub.add_parser("param", help="Search 34,111 structured parameter records")
    p_param.add_argument("query", nargs="*")
    p_param.add_argument("--status", choices=["measured", "derived_from_measured", "simulated", "projected"], default=None)
    p_param.add_argument("--limit", type=int, default=15)

    p_att = sub.add_parser("attack", help="Search referee attack vectors & experimental caveats")
    p_att.add_argument("query", nargs="*")
    p_att.add_argument("--limit", type=int, default=10)

    p_3d = sub.add_parser("fig3d", help="Search structured 3D CAD camera/lighting/HEX recipes")
    p_3d.add_argument("query", nargs="*")
    p_3d.add_argument("--limit", type=int, default=10)

    p_tr = sub.add_parser("traps", help="Search Fig. 1 conceptual-vs-experimental caption traps")
    p_tr.add_argument("query", nargs="*")
    p_tr.add_argument("--limit", type=int, default=10)

    args = ap.parse_args()
    {"stats": cmd_stats, "paper": cmd_paper, "param": cmd_param, "attack": cmd_attack, "fig3d": cmd_fig3d, "traps": cmd_traps}[args.cmd](args)


if __name__ == "__main__":
    main()

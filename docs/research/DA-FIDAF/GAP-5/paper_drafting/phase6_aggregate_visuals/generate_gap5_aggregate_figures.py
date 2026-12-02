"""Reproducible Aggregate-Only Figure Generator for DA-FIDAF EXP-GAP-5 (Phase 6).

Strictly uses ONLY committed aggregate statistics from:
- docs/research/DA-FIDAF/GAP-5/EXP_GAP_5_Protocol_v2_0.md
- docs/research/DA-FIDAF/GAP-5/GAP_5_FINAL_EXPERIMENT_REPORT.md

Zero Gate 2 raw outputs, per-seed values, or per-round logs are accessed.
Generates publication-quality vector PDF and 300-DPI PNG figures:
  - fig1_e6_closed_loop_architecture.{pdf,png}
  - fig2_edge_split_designs.{pdf,png}
  - fig3_holm_forest_plot.{pdf,png}
  - fig5_minaware_falsification.{pdf,png}
  - fig7_edge_protocol_shortcut.{pdf,png}
"""

from __future__ import annotations

import pathlib
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

OUT_DIR = pathlib.Path(__file__).resolve().parent
FINAL_REPORT = OUT_DIR.parents[1] / "GAP_5_FINAL_EXPERIMENT_REPORT.md"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# Exact 20 primary Holm-Bonferroni results transcribed verbatim from
# GAP_5_FINAL_EXPERIMENT_REPORT.md §2 (verified programmatically below).
HOLM_20 = [
    ("CIC", "F1_RECOVERY", "E6-S1 (Full vs Static)", +0.0358, -0.0136, +0.0853, "0.4073", "NS", ">0"),
    ("CIC", "F1_RECOVERY", "E6-S2 (Full vs Static)", +0.0303, -0.0287, +0.0893, "0.4073", "NS", ">0"),
    ("CIC", "F1_RECOVERY", "E6-S5 (Full vs Static)", +0.0368, -0.0161, +0.0897, "0.4073", "NS", ">0"),
    ("CIC", "F2_DEFENSE", "E6-S2 (Full vs C3-only)", -0.0001, -0.0031, +0.0029, "0.9263", "NS", ">0"),
    ("CIC", "F2_DEFENSE", "E6-S5 (Full vs C3-only)", +0.2129, +0.1400, +0.2857, "0.000196", "FAV", ">0"),
    ("CIC", "F3_FORGET", "E6-S1 (Full vs FineTune)*", +0.0029, -0.0013, +0.0070, "0.2872", "NS", "<0"),
    ("CIC", "F3_FORGET", "E6-S2 (Full vs FineTune)*", +0.0030, -0.0012, +0.0073, "0.2872", "NS", "<0"),
    ("CIC", "F3_FORGET", "E6-S5 (Full vs FineTune)*", +0.0054, +0.0007, +0.0102, "0.0876", "EXPL", "<0"),
    ("CIC", "F4_MINAWARE_F1", "E6-S1 (7B vs Full)", -0.0188, -0.0245, -0.0131, "6.56e-5", "ADV", ">0"),
    ("CIC", "F4_MINAWARE_F1", "E6-S2 (7B vs Full)", -0.0228, -0.0296, -0.0160, "6.56e-5", "ADV", ">0"),
    ("CIC", "F4_MINAWARE_F1", "E6-S5 (7B vs Full)", -0.0191, -0.0237, -0.0145, "1.82e-5", "ADV", ">0"),
    ("CIC", "F5_MINAWARE_FGT", "E6-S1 (7B vs Full)*", +0.0446, +0.0405, +0.0486, "<1e-8", "ADV", "<0"),
    ("CIC", "F5_MINAWARE_FGT", "E6-S2 (7B vs Full)*", +0.0459, +0.0421, +0.0497, "<1e-8", "ADV", "<0"),
    ("CIC", "F5_MINAWARE_FGT", "E6-S5 (7B vs Full)*", +0.0413, +0.0354, +0.0472, "7.0e-8", "ADV", "<0"),
    ("CIC", "F6_PREP", "E6-S1 (log1p20 vs clip10)", +0.0031, +0.0006, +0.0056, "0.0380", "FAV", ">0"),
    ("CIC", "F6_PREP", "E6-S1 (log1p20 vs Robust)", -0.0103, -0.0205, -0.0001, "0.0475", "ADV", ">0"),
    ("Edge-B", "F7_EDGE_B", "Static (Clean-19 vs TCP-7)", +0.0107, +0.0096, +0.0117, "<1e-8", "FAV", ">0"),
    ("Edge-B", "F7_EDGE_B", "Static (log1p20 vs Robust)", -0.0004, -0.0012, +0.0005, "0.3434", "NS", ">0"),
    ("Edge-A", "F8_EDGE_A", "Static (Clean-19 vs TCP-7)", -0.0009, -0.0035, +0.0016, "0.6869", "NS", ">0"),
    ("Edge-A", "F8_EDGE_A", "Static (log1p20 vs Robust)", -0.0011, -0.0037, +0.0014, "0.6869", "NS", ">0"),
]


def verify_against_committed_report() -> None:
    """Assert every plotted Holm mean diff and CI matches GAP_5_FINAL_EXPERIMENT_REPORT.md §2."""
    txt = FINAL_REPORT.read_text(encoding="utf-8")
    sec2 = txt[txt.index("## 2. Complete Primary Confirmatory"):txt.index("## 3. Descriptive Telemetry")]
    ci_matches = re.findall(
        r"\*{0,2}([+-]\d+\.\d+)\*{0,2} \(\[([+-]\d+\.\d+), ([+-]\d+\.\d+)\]\)",
        sec2.replace("`", ""),
    )
    assert len(ci_matches) == 20, f"Expected 20 Holm rows in Final Report §2, found {len(ci_matches)}"
    for idx, ((md_s, lo_s, hi_s), row) in enumerate(zip(ci_matches, HOLM_20)):
        assert abs(float(md_s) - row[3]) < 1e-9, f"Row {idx} mean_diff mismatch: {md_s} vs {row[3]}"
        assert abs(float(lo_s) - row[4]) < 1e-9, f"Row {idx} ci_low mismatch: {lo_s} vs {row[4]}"
        assert abs(float(hi_s) - row[5]) < 1e-9, f"Row {idx} ci_high mismatch: {hi_s} vs {row[5]}"
    print("Consistency check PASSED: 20/20 Holm diffs and 95% CIs match GAP_5_FINAL_EXPERIMENT_REPORT.md §2 verbatim.")


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig1_architecture() -> None:
    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    ax.text(
        5.25, 4.35,
        "EXP-GAP-5 Closed-Loop E6 Round Architecture (CICIoT2023, K = 10, R1-R3 Clean / R4-R10 Active)",
        ha="center", va="center", fontsize=10.5, fontweight="bold",
    )

    boxes = [
        (0.25, 2.55, 1.85, 1.25, "#E8F1FA", "#1B4F72", "Phase 1\nBenign Prequential\nEvaluation", "Evaluate M_{t-1} on\nbenign S_{t,k}; log\nF1@0.50 & pre-BCE"),
        (2.35, 2.55, 1.85, 1.25, "#E8F6F3", "#117864", "Phase 2\nLocal Drift\nProposals", "PSI >= 0.25 (5 bins)\nOR Page-Hinkley\n(delta=0.005, tau=0.10)"),
        (4.45, 2.55, 1.65, 1.25, "#FEF9E7", "#9A7D0A", "Phase 3\nRaw Quorum\nGate", "Require |A_t^cand| >= 3\nElse: 0 steps, 0 B,\nM_t = M_{t-1}"),
        (6.35, 2.55, 1.85, 1.25, "#F5EEF8", "#6C3483", "Phase 4\nLocal C3 Adapt\n(8 steps x 64)", "Prop. 32/32 replay\nvs. 7B 16/16 replay\nvs. FineTune 64/0"),
        (8.45, 2.55, 1.85, 1.25, "#FDEDEC", "#922B21", "Phase 5\nFrozen C1 v3 +\nC2 4-Tier Agg", "0.75/1.15/1.65 ->\nAccept/DW/Hold/Quar\n+ Quorum Veto (<3)"),
    ]

    for x, y, w, h, fc, ec, title, body in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12", facecolor=fc, edgecolor=ec, linewidth=1.4)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.36, title, ha="center", va="center", fontsize=8.5, fontweight="bold", color=ec)
        ax.text(x + w / 2, y + 0.34, body, ha="center", va="center", fontsize=7.4, color="#222222")

    for x_start in [2.12, 4.22, 6.12, 8.22]:
        ax.annotate("", xy=(x_start + 0.21, 3.17), xytext=(x_start, 3.17),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333"))

    # Phase 6 return loop box
    p6 = patches.FancyBboxPatch((2.6, 0.55), 5.3, 1.15, boxstyle="round,pad=0.06,rounding_size=0.12",
                                facecolor="#F4F6F6", edgecolor="#424949", linewidth=1.3)
    ax.add_patch(p6)
    ax.text(5.25, 1.38, "Phase 6 — Aggregation Commit & Selective Page-Hinkley Reset", ha="center", va="center", fontsize=8.6, fontweight="bold", color="#212F3D")
    ax.text(5.25, 0.90,
            "If |A_t^acc| >= 3: 0.5 WeightedFedAvg + 0.5 TrimmedMean(0.15) (|kept| >= 5), broadcast M_t, reset PH_k for Accept clients.\n"
            "Untouched Holdouts: D_prior_audit (forgetting BCE) and X_test (never used for probe, PSI, calibration, or adaptation).",
            ha="center", va="center", fontsize=7.5, color="#222222")

    ax.annotate("", xy=(7.95, 1.12), xytext=(9.37, 2.52),
                arrowprops=dict(arrowstyle="->", lw=1.4, color="#424949", connectionstyle="angle,angleA=-90,angleB=0,rad=8"))
    ax.annotate("", xy=(1.17, 2.52), xytext=(2.58, 1.12),
                arrowprops=dict(arrowstyle="->", lw=1.4, color="#424949", connectionstyle="angle,angleA=180,angleB=-90,rad=8"))

    save_fig(fig, "fig1_e6_closed_loop_architecture")


def make_fig2_edge_splits() -> None:
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.6, 4.4), gridspec_kw={"height_ratios": [1.0, 1.15]})

    # Panel A: Design B
    ax1.set_xlim(0, 100)
    ax1.set_ylim(0, 2.2)
    ax1.axis("off")
    ax1.text(0, 1.92, "A. Edge-IIoTset Design B (Capture-Order Contiguous Split; 19 Verified Files; Total = 346,450 rows)",
             fontsize=9.5, fontweight="bold", color="#1B4F72")
    segs = [
        (0, 67.2, "#2E86C1", "Train (70% rem)\n242,514 rows"),
        (67.2, 2.0, "#D35400", "2% buf"),
        (69.2, 14.4, "#28B463", "Val (15%)\n51,967"),
        (83.6, 2.0, "#D35400", "2% buf"),
        (85.6, 14.4, "#8E44AD", "Test (15%)\n51,969"),
    ]
    for x, w, col, lbl in segs:
        rect = patches.Rectangle((x, 0.55), w, 0.95, facecolor=col, edgecolor="white", linewidth=1.2, alpha=0.88)
        ax1.add_patch(rect)
        if w > 5:
            ax1.text(x + w / 2, 1.02, lbl, ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")
        else:
            ax1.text(x + w / 2, 0.28, lbl, ha="center", va="center", color="#A04000", fontsize=7.2, fontweight="bold")
    ax1.text(0, 0.05, "Live fail-closed guard on all 19 files: buf >= max_timestamp_inversion_span(f) + 1 (min margin +19 on OS_Fingerprinting). Proportional 25k/15k np.linspace caps.",
             fontsize=7.6, color="#333333")

    # Panel B: Design A
    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 2.5)
    ax2.axis("off")
    ax2.text(0, 2.22, "B. Edge-IIoTset Design A (Whole-File Disjoint Holdout; 19 Verified Files; Total = 346,926 rows)",
             fontsize=9.5, fontweight="bold", color="#1B4F72")
    blocks = [
        (0, 44, "#2E86C1", "Train (9 files, 175,000 rows)\n4 Normal: Distance, Flame, Soil, Water\n5 Attack: Backdoor, SYN_Flood, Password,\nSQL_inj, Vuln_scanner"),
        (46, 26, "#28B463", "Val (5 files, 95,000 rows)\n2 Normal: IR_Receiver, phValue\n3 Attack: DDoS_HTTP_Flood [T3],\nPort_Scanning, Uploading"),
        (74, 26, "#8E44AD", "Test (5 files, 76,926 rows)\n2 Normal: Heart_Rate, Sound_Sensor\n3 Attack: OS_Fingerprinting,\nRansomware, XSS"),
    ]
    for x, w, col, lbl in blocks:
        rect = patches.FancyBboxPatch((x, 0.52), w, 1.38, boxstyle="round,pad=0.04,rounding_size=0.15",
                                      facecolor=col, edgecolor="white", linewidth=1.2, alpha=0.88)
        ax2.add_patch(rect)
        ax2.text(x + w / 2, 1.21, lbl, ha="center", va="center", color="white", fontsize=7.5, fontweight="bold")
    ax2.text(0, 0.12, "Limitation T3: DDoS_HTTP_Flood (which drives the Design B Clean-19 vs TCP-7 recall drop of -0.1936) sits in Design A Val, not Test.",
             fontsize=7.7, fontweight="bold", color="#922B21")

    fig.tight_layout()
    save_fig(fig, "fig2_edge_split_designs")


def make_fig3_forest_plot() -> None:
    fig, ax = plt.subplots(figsize=(10.2, 7.6))
    y_pos = np.arange(len(HOLM_20))[::-1]

    tier_style = {
        "FAV": ("#1E8449", "o", "Confirmatory Holm Favorable (3)"),
        "ADV": ("#C0392B", "s", "Confirmatory Holm Adverse (7)"),
        "EXPL": ("#D68910", "^", "Exploratory Raw-Only [Adverse] (1)"),
        "NS": ("#5D6D7E", "D", "Non-Significant (9)"),
    }

    ax.axvline(0.0, color="#222222", linestyle="--", linewidth=1.0, zorder=1)
    seen = set()
    for y, row in zip(y_pos, HOLM_20):
        corp, fam, label, md, lo, hi, ph, tier, fdir = row
        col, mk, leg_lbl = tier_style[tier]
        lbl = leg_lbl if tier not in seen else None
        seen.add(tier)
        ax.errorbar(
            md, y, xerr=[[md - lo], [hi - md]],
            fmt=mk, color=col, ecolor=col, elinewidth=1.6, capsize=3, markersize=5.8,
            label=lbl, zorder=3,
        )
        # Right-side numeric annotation
        ax.text(0.305, y, f"{md:+.4f}  (p_H={ph})", va="center", ha="left", fontsize=7.8,
                color=col if tier in ("FAV", "ADV") else "#333333",
                fontweight="bold" if tier in ("FAV", "ADV") else "normal")

    # Visual separators between corpora
    ax.axhline(3.5, color="#BBBBBB", linestyle=":", linewidth=1.0)
    ax.axhline(1.5, color="#BBBBBB", linestyle=":", linewidth=1.0)

    yticks = [f"{r[0]} | {r[1]}: {r[2]}" for r in HOLM_20]
    ax.set_yticks(y_pos)
    ax.set_yticklabels(yticks, fontsize=8.0)
    ax.set_xlim(-0.06, 0.44)
    ax.set_xlabel("Matched-Seed Mean Difference with 95% Student-t Confidence Interval (n = 10, df = 9)")
    ax.set_title("EXP-GAP-5 Primary Corpus-Separated Holm-Bonferroni Outcomes (20 Tests Across 8 Families)", fontweight="bold", pad=10)
    ax.grid(axis="x", linestyle=":", alpha=0.45)
    ax.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.95)
    ax.text(-0.058, -1.75, "* Forgetting families F3 & F5: negative mean difference (< 0) is favorable; positive values indicate worse forgetting.",
            fontsize=7.6, color="#444444")

    fig.tight_layout()
    save_fig(fig, "fig3_holm_forest_plot")


def make_fig5_minaware() -> None:
    scenarios = ["E6-S1\n(Benign Drift)", "E6-S2\n(Drift + Label Flip)", "E6-S5\n(Drift + Sign Flip)"]
    x = np.arange(len(scenarios))
    w = 0.34

    # Exact values from GAP_5_FINAL_EXPERIMENT_REPORT.md §2 & §3.1
    f1_full = [0.8032, 0.7969, 0.8040]
    f1_full_sd = [0.0386, 0.0260, 0.0346]
    f1_min = [0.7844, 0.7741, 0.7849]
    f1_min_sd = [0.0329, 0.0340, 0.0316]
    f1_diffs = ["-0.0188\n(p_H=6.6e-5)", "-0.0228\n(p_H=6.6e-5)", "-0.0191\n(p_H=1.8e-5)"]

    fgt_full = [-0.0162, -0.0143, -0.0142]
    fgt_full_sd = [0.0941, 0.0910, 0.0915]
    fgt_min = [+0.0283, +0.0316, +0.0272]
    fgt_min_sd = [0.0980, 0.0919, 0.0981]
    fgt_diffs = ["+0.0446\n(p_H<1e-8)", "+0.0459\n(p_H<1e-8)", "+0.0413\n(p_H=7.0e-8)"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))

    ax1.bar(x - w / 2, f1_full, w, yerr=f1_full_sd, capsize=3.5, color="#2E86C1", label="ARM 5: Full DA-FIDAF (Prop. C3)")
    ax1.bar(x + w / 2, f1_min, w, yerr=f1_min_sd, capsize=3.5, color="#C0392B", label="ARM 6: 7B Minority-Aware (16/16)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(scenarios)
    ax1.set_ylim(0.68, 0.89)
    ax1.set_ylabel("Mean R5-R10 Pre-Adapt Macro-F1 @ 0.50")
    ax1.set_title("A. F4_CIC_MINAWARE_F1 (3/3 Adverse; Higher is Better)", fontweight="bold")
    ax1.grid(axis="y", linestyle=":", alpha=0.45)
    for i, d_txt in enumerate(f1_diffs):
        ax1.text(x[i], 0.855, d_txt, ha="center", va="bottom", fontsize=7.6, color="#922B21", fontweight="bold")
    ax1.legend(loc="lower left", fontsize=7.8)

    ax2.bar(x - w / 2, fgt_full, w, yerr=fgt_full_sd, capsize=3.5, color="#2E86C1", label="ARM 5: Full DA-FIDAF (Prop. C3)")
    ax2.bar(x + w / 2, fgt_min, w, yerr=fgt_min_sd, capsize=3.5, color="#C0392B", label="ARM 6: 7B Minority-Aware (16/16)")
    ax2.axhline(0.0, color="#222222", linestyle="--", linewidth=0.9)
    ax2.set_xticks(x)
    ax2.set_xticklabels(scenarios)
    ax2.set_ylim(-0.14, 0.19)
    ax2.set_ylabel("Prior-Audit Forgetting Delta (BCE)")
    ax2.set_title("B. F5_CIC_MINAWARE_FORGET (3/3 Adverse; Lower is Better)", fontweight="bold")
    ax2.grid(axis="y", linestyle=":", alpha=0.45)
    for i, d_txt in enumerate(fgt_diffs):
        ax2.text(x[i], 0.145, d_txt, ha="center", va="bottom", fontsize=7.6, color="#922B21", fontweight="bold")

    fig.suptitle("Honest Falsification of 7B Minority-Aware Replay + Unchanged clean_pw=0.10 (Bars: Mean +/- SD, n=10)",
                 fontsize=10.0, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "fig5_minaware_falsification")


def make_fig7_edge_shortcut() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 4.1), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Panel A: Aggregate X_test F1@0.50 across Design B and Design A
    designs = ["Edge Design B\n(Capture-Order)", "Edge Design A\n(Whole-File Holdout)"]
    x = np.arange(len(designs))
    w = 0.25
    c19 = [0.7741, 0.7056]
    c19_sd = [0.0016, 0.0059]
    tcp7 = [0.7634, 0.7065]
    tcp7_sd = [0.0020, 0.0058]
    rob = [0.7744, 0.7067]
    rob_sd = [0.0018, 0.0058]

    ax1.bar(x - w, c19, w, yerr=c19_sd, capsize=3, color="#2E86C1", label="Clean-19 + log1p20")
    ax1.bar(x, tcp7, w, yerr=tcp7_sd, capsize=3, color="#E67E22", label="TCP-7 + log1p20")
    ax1.bar(x + w, rob, w, yerr=rob_sd, capsize=3, color="#7D3C98", label="Clean-19 + RobustScaler")
    ax1.set_xticks(x)
    ax1.set_xticklabels(designs)
    ax1.set_ylim(0.65, 0.81)
    ax1.set_ylabel("Untouched X_test Macro-F1 @ 0.50")
    ax1.set_title("A. Edge-IIoTset Static Base-FL (F7 & F8)", fontweight="bold")
    ax1.grid(axis="y", linestyle=":", alpha=0.45)
    ax1.text(0, 0.785, "+0.0107\n(p_H < 1e-8)", ha="center", va="bottom", fontsize=7.8, color="#1E8449", fontweight="bold")
    ax1.text(1, 0.722, "-0.0009\n(NS; T3 caveat)", ha="center", va="bottom", fontsize=7.8, color="#5D6D7E", fontweight="bold")
    ax1.legend(loc="lower left", fontsize=7.8)

    # Panel B: Committed Design B DDoS_HTTP_Flood recall highlight
    arms_b = ["Clean-19\n(log1p20)", "TCP-7\n(log1p20)", "Clean-19\n(Robust)"]
    rec_http = [0.5836, 0.3900, 0.5918]
    cols_b = ["#2E86C1", "#E67E22", "#7D3C98"]
    bars = ax2.bar(arms_b, rec_http, width=0.52, color=cols_b)
    ax2.set_ylim(0.0, 0.72)
    ax2.set_ylabel("Per-File Recall @ 0.50")
    ax2.set_title("B. Design B DDoS_HTTP_Flood Recall", fontweight="bold")
    ax2.grid(axis="y", linestyle=":", alpha=0.45)
    for b, val in zip(bars, rec_http):
        ax2.text(b.get_x() + b.get_width() / 2, val + 0.015, f"{val:.4f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax2.annotate("-0.1936 drop\nwithout HTTP feats", xy=(1, 0.405), xytext=(1.0, 0.55),
                 ha="center", fontsize=7.8, color="#922B21", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#922B21", lw=1.2))

    fig.suptitle("Edge-IIoTset Protocol-Feature Sensitivity (Committed Aggregates Only, n=10; Design A DDoS_HTTP_Flood in Val [T3])",
                 fontsize=9.6, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "fig7_edge_protocol_shortcut")


if __name__ == "__main__":
    verify_against_committed_report()
    make_fig1_architecture()
    make_fig2_edge_splits()
    make_fig3_forest_plot()
    make_fig5_minaware()
    make_fig7_edge_shortcut()
    print("Generated all 5 aggregate-only figures (PDF + 300-DPI PNG) successfully.")

"""Heatmaps of annotated TOPs per cell (state x policy area, before and after AfD entry): round 1 as it is, and the projection
after round 2 for each simulated design.

Input: DATA_ROOT/labelling/annotation_sample/simulation/round2_cells_<frame>_rep<R>_n<N>.csv, written by
incivility_annotation/data/simulate_round2_designs.py --cell-projection (one row per cell: round-1 TOPs, expected new TOPs
and P(cell still empty) per design, conditional on the real candidates and the real round-1 TOPs).
Writes figures/sampling/round1_tops_per_cell.{pdf,png}, figures/sampling/round2_cells_<design>_n<N>.{pdf,png} (TOPs per cell) and
figures/sampling/round2_states_<design>_n<N>.{pdf,png} (TOPs per state and period: round 1, expected round 2 at N, a marker for
the total at the smaller --marker-file size, and the equal-total target).
Usage: norm_env/bin/python analysis/plot_round2_cells.py [--file round2_cells_supp_rep2000_n350.csv]
       [--marker-file round2_cells_supp_rep2000_n200.csv]
"""
import argparse, os, sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from dotenv import load_dotenv
from matplotlib.colors import LinearSegmentedColormap

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from utils.colors import ACCENT, PERIOD_LABELS, PRIMARY, SECONDARY, STATE_NAMES, apply_style, figsize, save_figure, seq_cmap  # noqa: E402

load_dotenv(REPO / ".env")
SIM_DIR = Path(os.environ["DATA_ROOT"]) / "labelling" / "annotation_sample" / "simulation"
CELL = ["state", "period", "policy_label"]
DESIGNS = {"Bfill": "stratified, filling allocation (proposed)", "B": "stratified, allocation by size", "A": "chain (priority sampling)"}

parser = argparse.ArgumentParser()
parser.add_argument("--file", default="round2_cells_supp_rep2000_n350.csv")
parser.add_argument("--marker-file", default="round2_cells_supp_rep2000_n200.csv", help="same layout, smaller n, for the markers")
args = parser.parse_args()
n_new = int(args.file.rsplit("_n", 1)[1].split(".")[0])
n_mark = int(args.marker_file.rsplit("_n", 1)[1].split(".")[0])

apply_style()
tab = pd.read_csv(SIM_DIR / args.file).set_index(CELL).sort_index()
mark = pd.read_csv(SIM_DIR / args.marker_file).set_index(CELL).sort_index()
assert mark.index.equals(tab.index)
cells_all = tab.index
areas = sorted(tab.index.get_level_values("policy_label").unique())
area_en = tab.reset_index().drop_duplicates("policy_label").set_index("policy_label").loc[areas, "policy_label_en"]
order = tab.groupby("state")["round1"].sum().sort_values().index.tolist()      # sparsest state in round 1 first
cmap = LinearSegmentedColormap.from_list("white_blues", ["#ffffff"] + [seq_cmap()(x) for x in np.linspace(0, 1, 6)])
vmax = np.ceil(max((tab["round1"] + tab[f"expected_new_{d}"]).max() for d in DESIGNS))


def cell_heatmap(total, empty, empty_label, name, title):
    """Two stacked panels (before / after the AfD entry) of `total` per cell, crosses where `empty`."""
    t_all = pd.DataFrame({"total": np.asarray(total, dtype=float), "empty": np.asarray(empty)}, index=cells_all)
    fig, axes = plt.subplots(2, 1, figsize=figsize("full", 1.25), sharex=True, layout="constrained")
    for ax, per in zip(axes, ["pre", "post"]):
        t = t_all.xs(per, level="period")
        m = t["total"].unstack("state").reindex(index=areas, columns=order)
        e = t["empty"].unstack("state").reindex(index=areas, columns=order).fillna(False).astype(bool)
        ax.set_facecolor("0.85")
        im = ax.imshow(m.to_numpy(dtype=float), cmap=cmap, vmin=0, vmax=vmax, aspect="auto")
        yy, xx = np.nonzero(e.to_numpy())
        ax.scatter(xx, yy, marker="x", s=12, color=ACCENT, linewidths=1, label=empty_label)
        ax.set_xticks(range(len(order)), [st.upper() for st in order], fontsize=7)
        ax.set_yticks(range(len(areas)), area_en, fontsize=7)
        ax.set_title(PERIOD_LABELS[per] + (", incl. after exit" if per == "post" else ""))
        ax.grid(False)
    cb = fig.colorbar(im, ax=axes, shrink=0.6, pad=0.01)
    cb.set_label("TOPs")
    fig.legend(*axes[1].get_legend_handles_labels(), loc="outside lower center", frameon=False)
    paths = save_figure(fig, name, stage="sampling", title=title)
    plt.close(fig)
    return paths


n_r1 = int(tab["round1"].sum())
print(cell_heatmap(tab["round1"], tab["round1"].to_numpy() == 0, "No TOP", "round1_tops_per_cell",
                   f"Round 1: annotated TOPs per cell, {n_r1} TOPs"))
for d, label in DESIGNS.items():
    filled = int((tab[f"p_empty_{d}"] < 0.5).sum())
    print(cell_heatmap(tab["round1"] + tab[f"expected_new_{d}"], tab[f"p_empty_{d}"] > 0.5, "Likely empty, P above 0.5",
                       f"round2_cells_{d}_n{n_new}", f"Round 2 projected, {label}: TOPs per cell after {n_new} new TOPs"))
    print(f"  {d}: cells with P(empty) below 0.5: {filled} of {len(tab)} (round 1: {(tab['round1'] > 0).sum()})")


# TOPs per state and period: round 1, expected round 2 at n_new, total at n_mark, equal-total target
GROUP = ["state", "period"]
r1_group = tab.groupby(GROUP)["round1"].sum()
target = (tab["round1"].sum() + n_new) / (2 * len(order))
y = np.arange(len(order))
for d, label in DESIGNS.items():
    exp_new = tab.groupby(GROUP)[f"expected_new_{d}"].sum()
    exp_mark = mark.groupby(GROUP)[f"expected_new_{d}"].sum()
    fig, axes = plt.subplots(1, 2, figsize=figsize("full", 0.6), sharey=True, sharex=True, layout="constrained")
    for ax, per in zip(axes, ["pre", "post"]):
        a = r1_group.xs(per, level="period").reindex(order, fill_value=0)
        b = exp_new.xs(per, level="period").reindex(order, fill_value=0)
        m = exp_mark.xs(per, level="period").reindex(order, fill_value=0)
        ax.barh(y, a, height=0.7, color=SECONDARY, label="Round 1, annotated")
        ax.barh(y, b, left=a, height=0.7, color=PRIMARY, edgecolor="white", linewidth=0.8, label=f"Round 2, expected at {n_new} new TOPs")
        ax.scatter(a + m, y, marker="|", s=40, color="black", linewidths=1, zorder=3, label=f"Total at {n_mark} new TOPs")
        ax.axvline(target, color=ACCENT, ls="--", lw=1, label=f"Equal total, {target:.1f}")
        ax.set(xlabel="TOPs", title=PERIOD_LABELS[per] + (", incl. after exit" if per == "post" else ""))
    axes[0].set_yticks(y, [STATE_NAMES[st] for st in order])
    axes[0].invert_yaxis()
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="outside lower center", ncol=2, frameon=False)
    print(save_figure(fig, f"round2_states_{d}_n{n_new}", stage="sampling",
                      title=f"Round 2 projected, {label}: TOPs per state and AfD period"))
    plt.close(fig)
    tot = (r1_group + exp_new).unstack("period").reindex(order)
    print(f"  {d}: total per state x period at {n_new}: min {tot.min().min():.1f}, max {tot.max().max():.1f}")

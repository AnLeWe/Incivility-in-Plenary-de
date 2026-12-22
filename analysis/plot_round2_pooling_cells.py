"""Heatmaps of annotated TOPs per cell (state x policy area, before and after AfD entry): round 1 as it is, and the projection
after wave 2 of the pooling design (docs/annotation_round2_pooling_design_2026-12-21.md).

Input: DATA_ROOT/labelling/annotation_sample/simulation/round2_cells_<version>_n<N>.csv, written by
incivility_annotation/data/simulate_round2_pooling.py (one row per cell: population, round-1 TOPs counted in m_h, expected new
TOPs and P(cell still empty) under the allocation), and round2_population_p30_v2share.parquet from the same script for the
English area labels. <version> is 'handed' (m_h counts the 356 round-1 TOPs handed to German pairs) or 'done' (the TOPs with two complete German reviews, 322 in the export of 2026-12-08 the figures were built from).
Writes figures/sampling/round1_tops_per_cell.{pdf,png}, figures/sampling/round2_cells_<version>_n<N>.{pdf,png} (TOPs per cell) and
figures/sampling/round2_states_<version>_n<N>.{pdf,png} (TOPs per state and period: round 1, expected wave 2 at N, a marker for
the total at the smaller --marker-n size, and the equal-total target), figures/sampling/round1_strata_<version>.{pdf,png} (the 64 draw
strata state x period x toxicity group with the round-1 TOPs only) and figures/sampling/round2_strata_<version>_n<N>.{pdf,png}
(the same strata: TOPs after both rounds as round 1 + wave 2, and the stratum's population share,
input round2_allocation_<version>_n<N>.csv of the same script).
Usage: norm_env/bin/python analysis/plot_round2_pooling_cells.py [--version handed] [--n 350] [--marker-n 300]
"""
import argparse
import os
import sys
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
CELL, GROUP = ["state", "period", "policy_label"], ["state", "period"]
VERSION_LABELS = {"handed": "round 1 = 356 handed out", "done": "round 1 = 322 finished by two"}

parser = argparse.ArgumentParser()
parser.add_argument("--version", default="handed", choices=list(VERSION_LABELS))
parser.add_argument("--n", type=int, default=350, help="wave-2 size of the main projection")
parser.add_argument("--marker-n", type=int, default=300, help="smaller wave-2 size, drawn as a marker in the state plot")
args = parser.parse_args()
n_new, n_mark, version = args.n, args.marker_n, args.version

apply_style()
tab = pd.read_csv(SIM_DIR / f"round2_cells_{version}_n{n_new}.csv").set_index(CELL).sort_index()
mark = pd.read_csv(SIM_DIR / f"round2_cells_{version}_n{n_mark}.csv").set_index(CELL).sort_index()
assert mark.index.equals(tab.index)
pop = pd.read_parquet(SIM_DIR / "round2_population_p30_v2share.parquet", columns=["policy_label", "policy_label_en"])
cells_all = tab.index
areas = sorted(tab.index.get_level_values("policy_label").unique())
area_en = pop.drop_duplicates("policy_label").set_index("policy_label").loc[areas, "policy_label_en"]
order = tab.groupby("state")["round1"].sum().sort_values().index.tolist()      # sparsest state in round 1 first
cmap = LinearSegmentedColormap.from_list("white_blues", ["#ffffff"] + [seq_cmap()(x) for x in np.linspace(0, 1, 6)])
vmax = np.ceil((tab["round1"] + tab["expected_new"]).max())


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
filled = int((tab["p_empty"] < 0.5).sum())
print(cell_heatmap(tab["round1"] + tab["expected_new"], tab["p_empty"] > 0.5, "Likely empty, P above 0.5",
                   f"round2_cells_{version}_n{n_new}",
                   f"Wave 2 projected ({VERSION_LABELS[version]}): TOPs per cell after {n_new} new TOPs"))
print(f"  cells with P(empty) below 0.5: {filled} of {len(tab)} (round 1: {(tab['round1'] > 0).sum()}), "
      f"expected cells with a TOP {len(tab) - tab['p_empty'].sum():.0f}")

# TOPs per state and period: round 1, expected wave 2 at n_new, total at n_mark, equal-total target
r1_group = tab.groupby(GROUP)["round1"].sum()
target = (n_r1 + n_new) / (2 * len(order))
y = np.arange(len(order))
exp_new = tab.groupby(GROUP)["expected_new"].sum()
exp_mark = mark.groupby(GROUP)["expected_new"].sum()
fig, axes = plt.subplots(1, 2, figsize=figsize("full", 0.6), sharey=True, sharex=True, layout="constrained")
for ax, per in zip(axes, ["pre", "post"]):
    a = r1_group.xs(per, level="period").reindex(order, fill_value=0)
    b = exp_new.xs(per, level="period").reindex(order, fill_value=0)
    m = exp_mark.xs(per, level="period").reindex(order, fill_value=0)
    ax.barh(y, a, height=0.7, color=SECONDARY, label="Round 1, counted")
    ax.barh(y, b, left=a, height=0.7, color=PRIMARY, edgecolor="white", linewidth=0.8, label=f"Wave 2, expected at {n_new} new TOPs")
    ax.scatter(a + m, y, marker="|", s=40, color="black", linewidths=1, zorder=3, label=f"Total at {n_mark} new TOPs")
    ax.axvline(target, color=ACCENT, ls="--", lw=1, label=f"Equal total, {target:.1f}")
    ax.set(xlabel="TOPs", title=PERIOD_LABELS[per] + (", incl. after exit" if per == "post" else ""))
axes[0].set_yticks(y, [STATE_NAMES[st] for st in order])
axes[0].invert_yaxis()
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="outside lower center", ncol=2, frameon=False)
print(save_figure(fig, f"round2_states_{version}_n{n_new}", stage="sampling",
                  title=f"Wave 2 projected ({VERSION_LABELS[version]}): TOPs per state and AfD period"))
plt.close(fig)
tot = (r1_group + exp_new).unstack("period").reindex(order)
print(f"  total per state x period at {n_new}: min {tot.min().min():.1f}, max {tot.max().max():.1f}")

# the 64 draw strata: TOPs after both rounds (round 1 + wave 2) and the stratum's share of the population
alloc = pd.read_csv(SIM_DIR / f"round2_allocation_{version}_n{n_new}.csv", index_col="stratum")
alloc["state"] = alloc["comb"].str.split("_").str[0]
alloc["period"] = alloc["comb"].str.split("_").str[1]
alloc["total"] = alloc["m_h"] + alloc["n_h"]
alloc["pop_share"] = alloc["N_h"] / alloc["N_h"].sum() * 100
cols = [("pre", 0), ("pre", 1), ("post", 0), ("post", 1)]
col_labels = [f"{PERIOD_LABELS[p]}\n{'score > 3 %' if tier else 'score <= 3 %'}" for p, tier in cols]
grid = {k: alloc.set_index(["state", "period", "tier"])[k].unstack(["period", "tier"]).reindex(index=order, columns=pd.MultiIndex.from_tuples(cols))
        for k in ["total", "m_h", "n_h", "pop_share"]}


def strata_grid(key, label, cell_text, name, title):
    """Two heatmaps over the 64 strata: the count `key` with `cell_text(i, j)` written in each cell, and the population share."""
    fig, axes = plt.subplots(1, 2, figsize=figsize("full", 0.75), sharey=True, layout="constrained")
    for ax, k, lab, text in [(axes[0], key, label, cell_text), (axes[1], "pop_share", "Share of the population, %",
                                                                lambda i, j: f"{grid['pop_share'].iat[i, j]:.1f}")]:
        m = grid[k].to_numpy(dtype=float)
        im = ax.imshow(m, cmap=cmap, vmin=0, aspect="auto")
        for i in range(m.shape[0]):
            for j in range(m.shape[1]):
                ax.text(j, i, text(i, j), ha="center", va="center", fontsize=7, color="white" if m[i, j] > 0.6 * np.nanmax(m) else "black")
        ax.set_xticks(range(len(cols)), col_labels, fontsize=7)
        ax.set_title(lab)
        ax.grid(False)
        fig.colorbar(im, ax=ax, shrink=0.8, pad=0.02)
    axes[0].set_yticks(range(len(order)), [STATE_NAMES[st] for st in order], fontsize=7)
    paths = save_figure(fig, name, stage="sampling", title=title)
    plt.close(fig)
    return paths


m_r1 = int(alloc["m_h"].sum())
print(strata_grid("m_h", "TOPs in round 1", lambda i, j: f"{int(grid['m_h'].iat[i, j])}", f"round1_strata_{version}",
                  f"The 64 draw strata, round 1 only ({m_r1} TOPs)"))
print(strata_grid("total", "TOPs after both rounds", lambda i, j: f"{int(grid['m_h'].iat[i, j])}+{int(grid['n_h'].iat[i, j])}",
                  f"round2_strata_{version}_n{n_new}", f"The 64 draw strata, round 1 ({m_r1} TOPs) + wave 2 at {n_new} new TOPs"))
print(f"  strata totals: min {alloc['total'].min()}, max {alloc['total'].max()}, wave-2 TOPs in the upper group {alloc.loc[alloc['tier'] == 1, 'n_h'].sum()} of {n_new}")

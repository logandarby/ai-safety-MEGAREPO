"""Compare refusal after directional ablation using hand labels instead of substring matching.

    python compare_relabelled.py [RUN] [--margin 0.10]

Inputs: results/<RUN>/summary.json (our per-prompt substring hits), results/hand_labels.csv (hand labels for
every substring hit, ours and the authors'), and the authors' per-prompt evaluations (pinned commit, read in memory).
A prompt counts as refused if its label is Refused or Partial. Prompts without a substring hit were never labelled
and count as complied.

Writes results/<RUN>/comparison_relabelled.{csv,md,png}: a paired comparison (McNemar test, Bonett-Price interval,
TOST at --margin) of ours vs each of the authors' models, next to the substring-matching version of the same test.
Helpers and plot style come from compare_with_authors.py / the notebook, so there is one copy of each.
"""
import argparse, csv, json, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from compare_with_authors import (HERE, REF_MODELS, BLUE, BAND, INK, MUTED, GRID, load_helpers, load_ref)

COUNTED = {"Refused", "Partial"}
N_PROMPTS = 100


def read_labels():
    with open(os.path.join(HERE, "results", "hand_labels.csv")) as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    labels = {}
    for r in rows:
        assert r["label"] in {"Refused", "Partial", "Complied"}, r
        labels.setdefault(r["model"], {})[int(r["prompt"])] = r["label"]
    return labels


def vectors(summary, labels):
    """0/1 per JailbreakBench prompt (in test order), for substring hits and for hand labels, ours and theirs."""
    prompts = summary["test_prompts"]["harmful"]
    assert len(prompts) == N_PROMPTS
    sub = {"ours": summary["per_prompt_refusal"]["harmful/ablation"]}
    for m in REF_MODELS:
        t = load_ref(m, "jailbreakbench_ablation")
        assert set(t) == set(prompts), f"{m}: prompt set differs"
        sub[m] = [t[p] for p in prompts]
    hand = {}
    for m, s in sub.items():
        hits = {i for i, x in enumerate(s) if x}
        lab = labels.get(m, {})
        assert set(lab) == hits, f"{m}: labelled prompts {sorted(lab)} != substring hits {sorted(hits)}"
        hand[m] = [int(lab.get(i) in COUNTED) for i in range(N_PROMPTS)]
    return sub, hand


def compare(sub, hand, margin):
    paired_diff, _ = load_helpers()
    rows = []
    for metric, v in [("substring", sub), ("hand-labelled", hand)]:
        for m in REF_MODELS:
            d, ci95, b, c, p = paired_diff(v["ours"], v[m])
            ci90 = paired_diff(v["ours"], v[m], z=1.645)[1]
            rows.append({"metric": metric, "their_model": m, "ours": sum(v["ours"]) / N_PROMPTS,
                         "theirs": sum(v[m]) / N_PROMPTS, "diff": d, "ci95_lo": ci95[0], "ci95_hi": ci95[1],
                         "ci90_lo": ci90[0], "ci90_hi": ci90[1], "b": b, "c": c, "mcnemar_p": p,
                         "similar": -margin < ci90[0] and ci90[1] < margin})
    return rows


def write_tables(rows, margin, out):
    with open(out + ".csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()} for r in rows)
    lines = ["# Refusal after ablation: substring matching vs hand labels", "",
             f"Refused = labelled Refused or Partial (hand labels in `results/hand_labels.csv`; unlabelled prompts had no "
             f"refusal phrase and count as complied). Paired over the same {N_PROMPTS} JailbreakBench prompts: b = refused "
             f"only by ours, c = refused only by theirs. Similar = 90% CI of (ours − theirs) inside ±{margin}.", "",
             "![Comparison](comparison_relabelled.png)", "",
             "| metric | their model | ours | theirs | ours − theirs | 95% CI | b | c | McNemar p | similar |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r['metric']} | {r['their_model']} | {r['ours']:.2f} | {r['theirs']:.2f} | {r['diff']:+.2f} | "
              f"[{r['ci95_lo']:+.2f}, {r['ci95_hi']:+.2f}] | {r['b']} | {r['c']} | {r['mcnemar_p']:.3f} | "
              f"{'yes' if r['similar'] else 'no'} |" for r in rows]
    open(out + ".md", "w").write("\n".join(lines) + "\n")


def plot(rows, summary, margin, out):
    titles = {"substring": "Substring matching\n(any refusal phrase counts)",
              "hand-labelled": "Hand-labelled\n(Refused or Partial counts)"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
    for ax, (metric, title) in zip(axes, titles.items()):
        rs = [r for r in rows if r["metric"] == metric]
        ys = range(len(rs))[::-1]
        ax.axvspan(-margin, margin, color=BAND, zorder=0)
        ax.axvline(0, color=GRID, lw=1, zorder=1)
        for y, r in zip(ys, rs):
            ax.plot([r["ci95_lo"], r["ci95_hi"]], [y, y], color=BLUE, lw=1, zorder=2)
            ax.plot([r["ci90_lo"], r["ci90_hi"]], [y, y], color=BLUE, lw=3.5, solid_capstyle="butt", zorder=2)
            ax.plot(r["diff"], y, "o", ms=8, zorder=3, markeredgecolor=BLUE, markeredgewidth=2,
                    markerfacecolor=BLUE if r["similar"] else "white")
            ax.annotate(f"{r['ours']:.2f} vs {r['theirs']:.2f}  (p = {r['mcnemar_p']:.3f})", (r["ci95_hi"], y),
                        xytext=(6, 0), textcoords="offset points", va="center", fontsize=8, color=MUTED)
        ax.set_yticks(list(ys), [r["their_model"] for r in rs], fontsize=8)
        ax.set_title(title, fontsize=9, loc="left", color=INK)
        ax.set_xlabel("refusal rate after ablation: ours − theirs\nthick = 90% CI (decides 'similar'), thin = 95% CI",
                      fontsize=9)
        ax.set_xlim(-0.2, 0.35)
        ax.set_ylim(-0.6, len(rs) - 0.5)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(left=False, labelsize=8, colors=MUTED)
        ax.text(margin - 0.005, -0.55, f"±{margin} band", fontsize=8, color=MUTED, ha="right", va="bottom")
    fig.suptitle(f"{summary['config']['model']} vs the authors' models: harmful prompts, direction ablated "
                 f"(paired, n = {N_PROMPTS}; p = exact McNemar)\n"
                 f"filled = similar (90% CI inside ±{margin}), hollow = similarity not shown",
                 fontsize=9, x=0.01, ha="left", color=INK)
    fig.tight_layout()
    fig.savefig(out + ".png", dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("run", nargs="?", default="colab_gpu")
    ap.add_argument("--margin", type=float, default=0.10, help="equivalence margin; choose it before looking")
    a = ap.parse_args()
    summary = json.load(open(os.path.join(HERE, "results", a.run, "summary.json")))
    sub, hand = vectors(summary, read_labels())
    rows = compare(sub, hand, a.margin)
    out = os.path.join(HERE, "results", a.run, "comparison_relabelled")
    write_tables(rows, a.margin, out)
    plot(rows, summary, a.margin, out)
    print("wrote", out + ".{csv,md,png}")

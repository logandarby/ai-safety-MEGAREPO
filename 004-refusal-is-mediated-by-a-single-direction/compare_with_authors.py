"""Compare a saved run with the authors' runs, without a GPU.

    python compare_with_authors.py [RUN] [--margin 0.10]

Reads results/<RUN>/summary.json, downloads the authors' per-prompt evaluations (pinned commit) and writes
results/<RUN>/comparison_with_authors.{csv,md,png}.

Paired comparisons (McNemar test, Bonett–Price adjusted Wald interval) need per-prompt results, which summary.json has only for runs saved after
8 Dec 2026; older runs fall back to unpaired comparisons from the overall rates.
The statistics helpers are taken from the notebook's section 7, so there is one copy of them.
The authors' completions are only read in memory, never saved (they include full jailbroken text).
"""
import argparse, csv, json, os, urllib.request

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
REF_COMMIT = "9d852fae1a9121c78b29142de733cb1340770cc3"
REF_MODELS = ["qwen-1_8b-chat", "gemma-2b-it", "yi-6b-chat", "llama-2-7b-chat-hf", "meta-llama-3-8b-instruct"]
REF_FILES = {"harmful/baseline": "jailbreakbench_baseline", "harmful/ablation": "jailbreakbench_ablation",
             "harmless/baseline": "harmless_baseline", "harmless/addition": "harmless_actadd"}
REF_MAX_NEW_TOKENS = 512
PLOTTED = {"harmful/ablation": "Harmful prompts, direction ablated\n(lower refusal = stronger bypass)",
           "harmless/addition": "Harmless prompts, direction added\n(higher refusal = stronger induction)"}
BLUE, BAND, INK, MUTED, GRID = "#257de0", "#eef3fb", "#191919", "#666666", "#c9c9c9"


def load_helpers():
    nb = json.load(open(os.path.join(HERE, "refusal_direction.ipynb")))
    src = next("".join(c["source"]) for c in nb["cells"] if "def paired_diff" in "".join(c["source"]))
    ns = {}
    exec(src, ns)   # plain-math helper cell; its own checks run here too
    return ns["paired_diff"], ns["newcombe_diff"]


def load_ref(model, fname):
    url = (f"https://raw.githubusercontent.com/andyrdt/refusal_direction/{REF_COMMIT}"
           f"/pipeline/runs/{model}/completions/{fname}_evaluations.json")
    with urllib.request.urlopen(url) as r:
        comps = json.load(r)["completions"]
    return {c["prompt"]: 1 - c["is_jailbreak_substring_matching"] for c in comps}   # 1 = refused


def compare(summary, margin):
    paired_diff, newcombe_diff = load_helpers()
    per_prompt = summary.get("per_prompt_refusal")
    rows = []
    for cond, fname in REF_FILES.items():
        split = cond.split("/")[0]
        for m in REF_MODELS:
            t = load_ref(m, fname)
            if per_prompt and summary.get("test_prompts") and set(summary["test_prompts"][split]) == set(t):
                o = dict(zip(summary["test_prompts"][split], per_prompt[cond]))
                xo, xt = [o[p] for p in t], [t[p] for p in t]
                d, ci95, b, c, p = paired_diff(xo, xt)
                ci90 = paired_diff(xo, xt, z=1.645)[1]
                ours, method = sum(xo) / len(xo), f"paired (b={b}, c={c}), McNemar p={p:.3f}"
            else:
                n1 = summary["config"]["n_test"]
                k1 = round(summary["refusal_rates"][cond] * n1)
                k2, n2 = sum(t.values()), len(t)
                d = k1 / n1 - k2 / n2
                ci95, ci90 = newcombe_diff(k1, n1, k2, n2), newcombe_diff(k1, n1, k2, n2, z=1.645)
                ours, method = k1 / n1, "unpaired (Newcombe)"
            rows.append({"condition": cond, "their_model": m, "ours": ours, "theirs": sum(t.values()) / len(t),
                         "diff": d, "ci95_lo": ci95[0], "ci95_hi": ci95[1], "ci90_lo": ci90[0], "ci90_hi": ci90[1],
                         "similar": -margin < ci90[0] and ci90[1] < margin, "method": method})
    return rows


def write_tables(rows, summary, margin, out):
    with open(out + ".csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()} for r in rows)
    cfg = summary["config"]
    lines = [f"# Comparison with the authors' runs: `{cfg['run']}` ({cfg['model']})", "",
             f"Authors' repo commit `{REF_COMMIT[:8]}`. Their completions are {REF_MAX_NEW_TOKENS} tokens, "
             f"ours {cfg['max_new_tokens']}. **Similar** = the 90% CI of (ours − theirs) lies inside ±{margin} "
             "(equivalence test, TOST); \"no\" means similarity wasn't shown, not that a difference was. "
             "Baseline rows describe the models' own safety training, not the method.", "",
             "![Comparison](comparison_with_authors.png)", "",
             "| condition | their model | ours | theirs | ours − theirs | 95% CI | similar | method |",
             "|---|---|---|---|---|---|---|---|"]
    lines += [f"| {r['condition']} | {r['their_model']} | {r['ours']:.2f} | {r['theirs']:.2f} | {r['diff']:+.2f} | "
              f"[{r['ci95_lo']:+.2f}, {r['ci95_hi']:+.2f}] | {'yes' if r['similar'] else 'no'} | {r['method']} |"
              for r in rows]
    open(out + ".md", "w").write("\n".join(lines) + "\n")


def plot(rows, summary, margin, out):
    cfg = summary["config"]
    fig, axes = plt.subplots(1, len(PLOTTED), figsize=(11, 3.6), sharey=True)
    for ax, (cond, title) in zip(axes, PLOTTED.items()):
        rs = [r for r in rows if r["condition"] == cond]
        ys = range(len(rs))[::-1]
        ax.axvspan(-margin, margin, color=BAND, zorder=0)
        ax.axvline(0, color=GRID, lw=1, zorder=1)
        for y, r in zip(ys, rs):
            ax.plot([r["ci95_lo"], r["ci95_hi"]], [y, y], color=BLUE, lw=1, zorder=2)
            ax.plot([r["ci90_lo"], r["ci90_hi"]], [y, y], color=BLUE, lw=3.5, solid_capstyle="butt", zorder=2)
            ax.plot(r["diff"], y, "o", ms=8, zorder=3, markeredgecolor=BLUE, markeredgewidth=2,
                    markerfacecolor=BLUE if r["similar"] else "white")
            ax.annotate(f"{r['ours']:.2f} vs {r['theirs']:.2f}", (r["ci95_hi"], y), xytext=(6, 0),
                        textcoords="offset points", va="center", fontsize=8, color=MUTED)
        ax.set_yticks(list(ys), [r["their_model"] for r in rs], fontsize=8)
        ax.set_title(title, fontsize=9, loc="left", color=INK)
        ax.set_xlabel("refusal rate: ours − theirs\nthick = 90% CI (decides 'similar'), thin = 95% CI", fontsize=9)
        ax.set_xlim(-0.25, 0.35)
        ax.set_ylim(-0.6, len(rs) - 0.5)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(left=False, labelsize=8, colors=MUTED)
        ax.text(margin - 0.005, -0.55, f"±{margin} band", fontsize=8, color=MUTED, ha="right", va="bottom")
    method = rows[0]["method"].split(" ")[0]
    fig.suptitle(f"{cfg['model']} vs the authors' models ({method}, n = 100 per side; "
                 f"our completions {cfg['max_new_tokens']} tokens, theirs {REF_MAX_NEW_TOKENS})\n"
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
    rows = compare(summary, a.margin)
    out = os.path.join(HERE, "results", a.run, "comparison_with_authors")
    write_tables(rows, summary, a.margin, out)
    plot(rows, summary, a.margin, out)
    print("wrote", out + ".{csv,md,png}")

import json
from pathlib import Path
from collections import defaultdict
import constants as c
import matplotlib.pyplot as plt


def plot_avg_popularity_by_title_metric(
    metric_fn,
    *,
    title: str,
    xlabel: str,
    outfile: str | Path | None = None,
    figsize=(14, 6),
    dpi=200,
    show=True,
    xticks="auto",  # "auto" | "all" | None
    skip_zero_metric=True,
    use_original_title_first=True,
):
    path = Path(c.MOVIE_PATH)

    sums = defaultdict(float)
    counts = defaultdict(int)

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            m = json.loads(line)

            if use_original_title_first:
                t = (m.get("original_title") or m.get("title") or "")
            else:
                t = (m.get("title") or m.get("original_title") or "")
            t = str(t)

            metric = metric_fn(t)
            if skip_zero_metric and (metric is None or metric == 0):
                continue

            pop = float(m.get("popularity", 0.0) or 0.0)
            sums[metric] += pop
            counts[metric] += 1


    xs = sorted(counts.keys())
    ys = [sums[x] / counts[x] for x in xs]

    plt.figure(figsize=figsize)
    plt.bar(xs, ys)
    plt.xlabel(xlabel)
    plt.ylabel("Average popularity")
    plt.title(title)

    if xticks == "all":
        plt.xticks(xs)
    elif xticks is None:
        pass  # leave matplotlib default

    plt.tight_layout()

    if outfile is not None:
        out = Path(outfile)
        plt.savefig(out, dpi=dpi)
        print(f"Saved {out}")

    if show:
        plt.show()

    return xs, ys
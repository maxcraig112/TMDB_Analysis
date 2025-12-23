from importlib.resources import path
from util import closest_grid, clamp01, loadMovies
from barchart import plot_avg_popularity_by_title_metric
from pathlib import Path
import numpy as np
import constants as c
from PIL import Image


def generateColourMap():
    movies = loadMovies(c.MOVIE_PATH)

    n = len(movies)
    width, height = closest_grid(n)

    pops = [float(m.get("popularity", 0.0)) for m in movies]
    # using the 2nd and 98th percentile to avoid outliers
    lo, hi = np.percentile(pops, [2, 98], method="linear")
    
    diff = (hi - lo)

    img = Image.new("RGB", (width, height), (0, 0, 0))
    px = img.load()

    for i, p in enumerate(pops):
        x, y = i % width, i // width
        t = clamp01((p - lo) / diff)
        t = t ** 0.5
        r = int(round(255 * (1.0 - t)))
        g = int(round(255 * t))
        px[x, y] = (r, g, 0)

    out = Path(f"{c.SAVE_PATH}movies_colour_map.png")
    img.save(out)
    print(f"Saved {out} ({width}x{height}), min={lo}, max={hi}, lo={lo}, hi={hi}")

def generateBarCharts():
    word_count = lambda s: len([w for w in s.strip().split() if w])
    char_len = lambda s: len(s)

    plot_avg_popularity_by_title_metric(
        char_len,
        title="Average popularity by title length",
        xlabel="Title length (characters)",
        outfile=f"{c.SAVE_PATH}title_length_vs_avg_popularity.png",
        xticks="auto",
    )

    plot_avg_popularity_by_title_metric(
        word_count,
        title="Average popularity by title word count",
        xlabel="Number of words in title",
        outfile=f"{c.SAVE_PATH}avg_popularity_by_title_word_count.png",
        xticks="all",
        show=False,
    )


if __name__ == "__main__":
    generateColourMap()
    generateBarCharts()

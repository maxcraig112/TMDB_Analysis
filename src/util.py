import math
import json

def closest_grid(n: int) -> tuple[int, int]:
    w = max(1, int(math.sqrt(n)))
    h = math.ceil(n / w)
    w2 = w + 1
    h2 = math.ceil(n / w2)
    return (w2, h2) if abs(w2 - h2) < abs(w - h) else (w, h)


def clamp01(x: float) -> float:
    return 0.0 if x < 0.0 else 1.0 if x > 1.0 else x

def loadMovies(path: str) -> list[dict]:
    movies = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                movies.append(json.loads(line))
    return movies
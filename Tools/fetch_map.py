"""Add local map detail (roads, rivers, forest, villages) around the places in Tables/Places.csv.

Optional. Python 3.9+, standard library only. Data: OpenStreetMap contributors (ODbL), through the public Overpass API.
Only the edges of 0.1 degree squares (about 8 x 11 km) are sent, never names or exact homes.
Run "fetch_map.py" to see how many squares are needed and "fetch_map.py --yes" to fetch them.
"""
import csv
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
API = "https://overpass-api.de/api/interpreter"
MOST = 25
SIZE = 4194304
ROADS = {"motorway": "r0", "trunk": "r0", "primary": "r1", "secondary": "r2", "tertiary": "r3", "unclassified": "r4", "residential": "r4"}
RANK = {"city": 0, "town": 1, "village": 2, "hamlet": 3}
DETAIL = "wood water river rail r0 r1 r2 r3 r4 town".split()

def xy(lat, lon):
    return (round((lon + 180) / 360 * SIZE),
            round((.5 - math.log(math.tan(math.pi / 4 + lat * math.pi / 360)) / (2 * math.pi)) * SIZE))

def thin(pts, tol=6):
    """Douglas-Peucker: drop points that do not change the shape at this scale (1 unit is about 7 m)."""
    if len(pts) < 3:
        return pts
    keep, stack = {0, len(pts) - 1}, [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x0, y0), (x1, y1) = pts[a], pts[b]
        dx, dy = x1 - x0, y1 - y0
        length, far, at = math.hypot(dx, dy), 0, None
        for i in range(a + 1, b):
            x, y = pts[i]
            d = abs(dy * (x - x0) - dx * (y - y0)) / length if length else math.hypot(x - x0, y - y0)
            if d > far:
                far, at = d, i
        if at is not None and far * 10 > tol:
            keep.add(at)
            stack += [(a, at), (at, b)]
    return [pts[i] for i in sorted(keep)]

def pack(geometry):
    pts = thin([xy(p["lat"], p["lon"]) for p in geometry if p])
    out = list(pts[0])
    for a, b in zip(pts, pts[1:]):
        out += [b[0] - a[0], b[1] - a[1]]
    return out

def layer(tags):
    if tags.get("highway") in ROADS:
        return ROADS[tags["highway"]]
    if tags.get("railway") == "rail":
        return "rail"
    if tags.get("waterway") == "river":
        return "river"
    if tags.get("natural") == "water":
        return "water"
    if tags.get("natural") == "wood" or tags.get("landuse") == "forest":
        return "wood"
    if tags.get("landuse") == "residential":
        return "town"

def fetch(row, col):
    box = f"{row / 10:.1f},{col / 10:.1f},{(row + 1) / 10:.1f},{(col + 1) / 10:.1f}"
    query = f"""[out:json][timeout:50][bbox:{box}];(
way[highway~"^({'|'.join(ROADS)})$"];way[railway=rail];way[waterway=river];way[natural=water];
way[natural=wood];way[landuse~"^(forest|residential)$"];node[place~"^({'|'.join(RANK)})$"];);out tags geom;"""
    request = urllib.request.Request(API, urllib.parse.urlencode({"data": query}).encode(), {"User-Agent": "family-tree-template/1.0"})
    for wait in (5, 15, None):
        try:
            with urllib.request.urlopen(request, timeout=60) as answer:
                return json.load(answer)["elements"]
        except OSError as err:
            if wait is None:
                raise
            print("  busy, trying again:", err)
            time.sleep(wait)

def main():
    with (TOOLS.parent / "Tables" / "Places.csv").open(encoding="utf-8-sig", newline="") as stream:
        cells = sorted({(math.floor(float(r["lat"]) * 10), math.floor(float(r["lon"]) * 10)) for r in csv.DictReader(stream)})
    path = TOOLS / "basemap.json"
    base = json.loads(path.read_text(encoding="utf-8"))
    done = {tuple(c) for c in base.get("cells", [])}
    todo = [c for c in cells if c not in done]
    print(f"{len(todo)} squares to fetch, {len(cells) - len(todo)} already in the map")
    if len(done) + len(todo) > MOST:
        raise SystemExit(f"More than {MOST} squares. The page would become slow, so remove distant places or raise MOST.")
    if "--yes" not in sys.argv:
        return
    known = {json.dumps(s) for k in DETAIL for s in base[k]}
    for n, cell in enumerate(todo):
        if n:
            time.sleep(2)
        print(f"  {n + 1}/{len(todo)}")
        for e in fetch(*cell):
            tags = e.get("tags", {})
            if e["type"] == "node":
                name, (x, y) = tags.get("name"), xy(e["lat"], e["lon"])
                rank = RANK[tags["place"]]
                # A city is already drawn when the built-in map has the same name nearby.
                near = any(p[0] == name and math.hypot(p[1] - x, p[2] - y) < 1500 for p in base["places"])
                if name and not near:
                    base["places"].append([name, x, y, rank, 10])
                continue
            kind = layer(tags)
            if kind and len(e.get("geometry", [])) > 1:
                shape = pack(e["geometry"])
                if json.dumps(shape) not in known:
                    known.add(json.dumps(shape))
                    base[kind].append(shape)
        base.setdefault("cells", []).append(list(cell))
        base["places"].sort(key=lambda p: (p[3], p[4]))
        path.write_text(json.dumps(base, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"basemap.json is now {path.stat().st_size // 1024} kB. Run Tools/build.py to rebuild the page.")

if __name__ == "__main__":
    main()

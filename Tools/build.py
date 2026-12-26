"""Validate the project and rebuild the private offline viewer. Python 3.9+, standard library only."""
import csv
import json
import os
import re
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote, urlsplit
from graphlib import TopologicalSorter, CycleError

TOOLS = Path(__file__).resolve().parent
# Without an argument the project itself is built. "build.py Primer" builds the fictional example.
ROOT = (TOOLS.parent / (sys.argv[1] if len(sys.argv) > 1 else ".")).resolve()
SCHEMA = {
    "Sources": ("S", "id title kind citation locator url file accessed notes"),
    "People": ("P", "id name aliases privacy status source_ids notes sex occupation home place_ids highlight"),
    "Relationships": ("R", "id from_id to_id type status source_ids notes"),
    "Events": ("E", "id person_ids event date_text sort_year place status source_ids notes"),
    "Questions": ("Q", "id person_ids question status next_search source_ids notes"),
    "Places": ("L", "id name lat lon notes"),
}
PARENTS = {"parent", "biological_parent", "adoptive_parent", "step_parent"}
TYPES = PARENTS | {"partner", "spouse", "former_spouse", "sibling", "half_sibling"}
REQUIRED = {"Sources":"title kind citation locator", "People":"name privacy status source_ids",
            "Relationships":"from_id to_id type status source_ids", "Events":"person_ids event status source_ids",
            "Questions":"question status", "Places":"name lat lon"}

def check(ok, message):
    if not ok:
        raise ValueError(message)

def read_tables():
    data, by_id, errors = {}, {}, []
    for table, (prefix, fields) in SCHEMA.items():
        rows = data[table] = []
        path = ROOT / 'Tables' / (table + '.csv')
        with path.open(encoding='utf-8-sig', newline='') as stream:
            rd = csv.DictReader(stream, strict=True)
            check(rd.fieldnames == fields.split(), f"{table}.csv expected columns {fields}")
            for row in rd:
                label = f"{table}.csv line {rd.line_num}"
                if None in row or None in row.values():
                    errors.append(label + " has the wrong field count")
                    continue
                item = {k:v.strip() for k,v in row.items()}
                if not any(item.values()):
                    continue
                key = item["id"]
                if not re.fullmatch(prefix + r"[0-9]+", key) or key in by_id:
                    errors.append(label + " invalid or repeated ID " + key)
                    continue
                item["_location"] = label
                by_id[key] = item
                rows.append(item)
    edges, pairs = {}, set()
    for table, rows in data.items():
        for r in rows:
            label = r.pop("_location")
            try:
                for k in REQUIRED[table].split():
                    check(r[k], "missing " + k)
                if "status" in r:
                    choices = {"open","blocked","resolved"} if table == "Questions" else {"supported","family","lead"}
                    check(r["status"] in choices, "invalid status")
                if table == "Sources":
                    if r["url"]:
                        u = urlsplit(r["url"])
                        check(u.scheme in {"http","https"} and u.hostname and not u.username
                              and not re.search(r"[\s\\]",r["url"]), "use a public http(s) URL")
                    if r["file"]:
                        f = Path(r["file"])
                        check(not f.is_absolute() and ".." not in f.parts and "\\" not in r["file"]
                              and ":" not in r["file"], "use a project-relative path")
                        target = (ROOT / f).resolve()
                        check(ROOT in target.parents and target.is_file(), "missing or outside project " + str(f))
                        r["file_link"] = "../" + quote(f.as_posix())
                if table == "People":
                    check(r["privacy"] in {"living","deceased","unknown"}, "invalid privacy")
                    check(r["sex"] in {"","m","f"}, "sex must be m, f or empty")
                if table == "Places":
                    check(-90 <= float(r["lat"]) <= 90 and -180 <= float(r["lon"]) <= 180, "invalid coordinates")
                if table == "Events":
                    check(not r["sort_year"] or re.fullmatch(r"-?[0-9]{1,4}",r["sort_year"]), "invalid sort_year")
                if table == "Questions":
                    check(r["notes"] if r["status"] == "resolved" else r["next_search"], "give a next search or resolution")
                if table == "Relationships":
                    a,b,kind = r["from_id"],r["to_id"],r["type"]
                    check(kind in TYPES and a!=b, "unknown relationship type or self-link")
                    pair = (kind, a, b) if kind in PARENTS else (kind,*sorted([a,b]))
                    check(pair not in pairs, "duplicate relationship")
                    pairs.add(pair)
                    r["person_ids"] = a + "|" + b
                    if kind in PARENTS and r["status"] != "lead":
                        edges.setdefault(b,set()).add(a)
                for key,prefix in [("source_ids","S"),("person_ids","P"),("place_ids","L")]:
                    if key not in r:
                        continue
                    ids = [x.strip() for x in r[key].split("|")] if r[key] else []
                    check(len(ids)==len(set(ids)), "repeated " + key)
                    for i in ids:
                        check(i.startswith(prefix) and i in by_id, "missing reference " + i)
                        if prefix == "P" and table != "Questions" and by_id[i]["status"] == "lead":
                            check(r["status"] == "lead", "reference to a lead must be marked lead")
                    r[key] = ids
            except ValueError as err:
                errors.append(f"{label} ({r['id']}) {err}")
    try:
        tuple(TopologicalSorter(edges).static_order())
    except CycleError as err:
        errors.append("Parent cycle " + " -> ".join(err.args[1]))
    check(not errors, "\n".join(errors))
    return data

def main():
    data = read_tables()
    template = (TOOLS / "viewer.html").read_text(encoding="utf-8")
    check(all(template.count(m) == 1 for m in ("__TABLES__", "__BASEMAP__", "__OLDMAPS__")), "Missing template marker")
    base = (TOOLS / "basemap.json").read_text(encoding="utf-8").replace("<",r"\u003c")
    old = json.loads((TOOLS / "old-maps.json").read_text(encoding="utf-8")) if ROOT == TOOLS.parent else []
    for m in old:
        check((ROOT / "Results" / m["file"]).is_file(), "old-maps.json: missing Results/" + m["file"])
        check(m["west"] < m["east"] and m["south"] < m["north"], "old-maps.json: wrong edges for " + m["file"])
    old = json.dumps(old).replace("<",r"\u003c")
    raw = json.dumps({t: rows for t, rows in data.items() if t != "Questions"}, ensure_ascii=True).replace("<",r"\u003c").replace(">",r"\u003e").replace("&",r"\u0026")
    out = ROOT / "Results" / "Family tree.html"
    out.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile("w",encoding="utf-8",delete=False,dir=out.parent) as tmp:
        tmp.write(template.replace("__BASEMAP__",base).replace("__OLDMAPS__",old).replace("__TABLES__",raw))
    os.replace(tmp.name, out)
    print("Built", out.relative_to(TOOLS.parent).as_posix(), {t:len(rows) for t,rows in data.items()})

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, csv.Error) as err:
        raise SystemExit("Build stopped. Check your tables.\n" + str(err))

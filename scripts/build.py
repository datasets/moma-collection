"""Build data/*.csv from archive/tmp/Artworks.csv and Artists.csv (run scripts/fetch.py first).
    python3 scripts/build.py        (standard library only)

artworks.csv keeps one row per object with plain column names: MoMA's parenthesised multi-artist
fields, such as "(American) (French)", become "American; French", `year` is the first four-digit
year in MoMA's free-text date (our derivation) and Cataloged Y/N becomes true/false. Image URLs,
artist bios and life dates (in artists.csv instead), OnView, the full dimensions text and the
less-used measurement columns are dropped; line breaks inside a field become
spaces; everything else is as published.
artists.csv is MoMA's artist table (0 for an unknown end year becomes empty).
acquisitions-by-year.csv counts works by acquisition year, and among works by a single artist with
a recorded gender, those by women. Stops if MoMA's column headers change.
"""
import collections, csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "archive" / "tmp"
csv.field_size_limit(10**7)
WORKS = ["Title", "Artist", "ConstituentID", "ArtistBio", "Nationality", "BeginDate", "EndDate", "Gender", "Date", "Medium",
         "Dimensions", "CreditLine", "AccessionNumber", "Classification", "Department", "DateAcquired", "Cataloged", "ObjectID",
         "URL", "ImageURL", "OnView", "Circumference (cm)", "Depth (cm)", "Diameter (cm)", "Height (cm)", "Length (cm)",
         "Weight (kg)", "Width (cm)", "Seat Height (cm)", "Duration (sec.)"]
ARTISTS = ["ConstituentID", "DisplayName", "ArtistBio", "Nationality", "Gender", "BeginDate", "EndDate", "Wiki QID", "ULAN"]
WOMEN = {"female", "transgender woman", "female (transwoman)"}


def read(name, header):
    with open(TMP / name, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        if r.fieldnames != header:
            raise SystemExit(f"build: {name} header changed: {r.fieldnames}")
        return list(r)


def multi(v):
    """'(American) (French)' -> 'American; French'; '()' parts become empty; nested brackets are kept."""
    parts, depth, cur = [], 0, ""
    for ch in v or "":
        if ch == "(":
            if depth:
                cur += ch
            depth += 1
        elif ch == ")" and depth:
            depth -= 1
            if depth:
                cur += ch
            else:
                parts.append(cur.strip())
                cur = ""
        elif depth:
            cur += ch
    return "; ".join(parts) if any(parts) else ""


def year(v):
    m = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", v or "")
    return m.group(1) if m else ""


def num(v):
    try:
        return f"{round(float(v), 1):g}" if v and float(v) > 0 else ""
    except ValueError:
        return ""


def write(path, header, rows):
    with open(ROOT / "data" / path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows([[re.sub(r"\s*[\r\n]+\s*", " ", str(v)).strip() for v in row] for row in rows])
    print(f"data/{path}: {len(rows)} rows")


works = sorted(read("Artworks.csv", WORKS), key=lambda x: int(x["ObjectID"]))
write("artworks.csv",
      ["object_id", "accession_number", "title", "artist", "constituent_ids", "nationality", "gender", "date", "year", "medium",
       "classification", "department", "date_acquired", "credit_line", "height_cm", "width_cm", "cataloged", "url"],
      [[x["ObjectID"], x["AccessionNumber"], x["Title"], x["Artist"], x["ConstituentID"], multi(x["Nationality"]), multi(x["Gender"]),
        x["Date"], year(x["Date"]), x["Medium"], x["Classification"], x["Department"], x["DateAcquired"], x["CreditLine"],
        num(x["Height (cm)"]), num(x["Width (cm)"]), {"Y": "true", "N": "false"}.get(x["Cataloged"], ""), x["URL"]] for x in works])

artists = sorted(read("Artists.csv", ARTISTS), key=lambda x: int(x["ConstituentID"]))
write("artists.csv", ["constituent_id", "name", "nationality", "gender", "birth_year", "death_year", "wikidata_id", "ulan_id"],
      [[x["ConstituentID"], x["DisplayName"], x["Nationality"], x["Gender"], x["BeginDate"] if x["BeginDate"] != "0" else "",
        x["EndDate"] if x["EndDate"] != "0" else "", x["Wiki QID"], x["ULAN"]] for x in artists])

by = collections.defaultdict(lambda: [0, 0, 0])
for x in works:
    y = x["DateAcquired"][:4]
    if not y:
        continue
    by[y][0] += 1
    g = multi(x["Gender"]).lower()
    if x["ConstituentID"] and "," not in x["ConstituentID"] and g:
        by[y][1] += 1
        by[y][2] += g in WOMEN
write("acquisitions-by-year.csv", ["year", "works_acquired", "works_single_artist_known_gender", "works_by_women"],
      [[y, *v] for y, v in sorted(by.items())])

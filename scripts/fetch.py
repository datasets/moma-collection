"""Download MoMA's collection files into archive/.
    python3 scripts/fetch.py        (standard library only)

The Museum of Modern Art publishes its collection metadata (Artworks.csv, Artists.csv) in the
GitHub repository MuseumofModernArt/collection, through Git LFS, so the files come from
media.githubusercontent.com (raw.githubusercontent.com serves only the LFS pointer). archive/ keeps
only sources.json (URL, bytes, sha256, upstream commit, date); the 74 MB download goes to
archive/tmp/, which is git-ignored. Requests carry an identified User-Agent; no personal details.
"""
import datetime, hashlib, json, os, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
TMP = ARCHIVE / "tmp"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://media.githubusercontent.com/media/MuseumofModernArt/collection/main/"
API = "https://api.github.com/repos/MuseumofModernArt/collection/commits?per_page=1"


def get(url, headers=None):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})}), timeout=300) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


TMP.mkdir(parents=True, exist_ok=True)
files = []
for name in ("Artworks.csv", "Artists.csv"):
    body = get(BASE + name)
    if body.startswith(b"version https://git-lfs"):
        raise SystemExit(f"fetch: {name}: got the LFS pointer, not the file")
    (TMP / name).write_bytes(body)
    files.append({"name": name, "url": BASE + name, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{name}: {len(body)} bytes")
# GitHub's API refuses many anonymous calls from shared runners, so use the job's token when there is one.
token = os.environ.get("GH_TOKEN")
commit = json.loads(get(API, {"Authorization": f"Bearer {token}"} if token else None))[0]
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "upstreamCommit": commit["sha"], "upstreamCommitDate": commit["commit"]["committer"]["date"], "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")

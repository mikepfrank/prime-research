"""Build the offline second edition without writing to site/ or deploying it."""
from pathlib import Path, PurePosixPath
from html.parser import HTMLParser
from urllib.parse import urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import csv
import hashlib
import io
import json
import math
import re

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT/"web"
FIRST = ROOT/"site"
NOTE = ROOT/"research/note-03"
PREVIEW = ROOT/"checks/site-v2"
RELEASE = ROOT/"releases/prime-spectra-netlify-v2.zip"
FIXED = (2026, 12, 29, 0, 0, 0)
ORIGINAL = [
    "assets/Inter-license.txt", "assets/Inter_400Regular.ttf", "assets/Inter_700Bold.ttf",
    "assets/Lora-license.txt", "assets/Lora_400Regular.ttf", "assets/Lora_400Regular_Italic.ttf",
    "assets/data.js", "assets/mark.svg", "assets/site.css", "assets/site.js",
    "files/Prime-Detection-and-Spectral-Resolution.pdf", "files/prime_sampling.py",
    "files/scores.csv", "index.html"
]
DATA = ["recovered.csv","precision.csv","verification.txt","ordinates-740.txt","cell-threshold.txt"]


def require(test, explanation):
    if not test:
        raise ValueError(explanation)


def rows(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def chart_data():
    values = [None, None]
    for n, r in enumerate(rows(NOTE/"recovered.csv"),2):
        power = int(r["exponent"])
        ref = math.log(n)/power if power else 0
        require(n == int(r["n"]) and float(r["lower"]) <= ref <= float(r["upper"]),
                f"Stored label or interval at {n}")
        require(all(re.fullmatch(r"-?\d+\.\d{12}",r[k]) for k in ("lower","upper")),
                f"Outward rounding format at {n}")
        values.append([power,r["lower"],r["upper"]])
    exponents = [r[0] for r in values[2:]]
    require(len(values)==501 and exponents.count(1)==95 and exponents.count(0)==385,
            "Counts differ from the finite result")
    runs = [[int(r["fraction_bits"]),int(r["last_unique"]),
             [int(j) for j in r["possible_exponents"].split()]] for r in rows(NOTE/"precision.csv")]
    require(len(runs)==19 and runs[10][0:2]==[512,119] and runs[15]==[720,500,[]],
            "Check fixed markers and opening position")
    comparison = rows(ROOT/"research/note-02/scores-251-500.csv")
    neighbors = [[int(r["n"]),float(r["score"])] for r in comparison if 343<=int(r["n"])<=353]
    require(len(neighbors)==11 and abs(neighbors[5][1]-1.6742)<.00005,"348 example")
    packed = json.dumps(dict(rows=values,runs=runs,neighbors=neighbors),separators=(",",":"))
    return ("'use strict';\nwindow.primeData="+packed+";\n").encode("ascii")


def archive(files):
    result = io.BytesIO()
    with ZipFile(result,"w") as z:
        for name,contents in sorted(files.items()):
            path = PurePosixPath(name)
            require(not path.is_absolute() and ".." not in path.parts and "\\" not in name, name)
            require(contents and b"HANDOFF.md" not in contents, name)
            info = ZipInfo(name,FIXED)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info,contents,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(result) as z:
        require(z.testzip() is None and len(z.namelist())==len(files),"CRC or entry count mismatch")
        for name,data in files.items():
            require(z.read(name)==data,name)
    return result.getvalue()


class Links(HTMLParser):
    def __init__(self, data):
        super().__init__()
        self.ids, self.urls = set(), []
        self.feed(data.decode("utf-8"))

    def handle_starttag(self, tag, attrs):
        for k,v in attrs:
            if k=="id":
                require(v not in self.ids, f"Duplicate id {v}")
                self.ids.add(v)
            if k in ("src","href"):
                self.urls.append(v)


def check_links(files):
    pages={name: Links(data) for name,data in files.items() if name.endswith(".html")}
    total = 0
    for page,parsed in pages.items():
        for url in parsed.urls:
            target = urlsplit(url)
            if target.scheme:
                require(target.scheme=="https" and target.hostname=="github.com",
                        f"Unexpected external destination {url}")
                continue
            name = target.path or page
            require(name in files, f"Missing resource {name}")
            if target.fragment and name in pages:
                require(target.fragment in pages[name].ids, f"Missing anchor {url}")
            total+=1
    for name,data in files.items():
        if name.endswith(".css"):
            for url in re.findall(r"url\(([^)]+)\)",data.decode()):
                require(str(PurePosixPath(name).parent / url) in files, url)
                total+=1
    print(f"Checked {total} local references in the two pages and their styles")


def build():
    # Use explicit allowlists for both archives. No project metadata is copied.
    reproduce = ["scripts/recover_table.py","scripts/audit_table.py","scripts/table_precision.py",
                 "scripts/cell_threshold.py",
                 "site/files/prime_sampling.py",*["research/note-03/"+name for name in DATA]]
    bundle = {name:(ROOT/name).read_bytes() for name in reproduce}
    bundle["README.txt"] = (WEB/"reproduction.txt").read_bytes()
    files = {("original.html" if name=="index.html" else name):(FIRST/name).read_bytes()
             for name in ORIGINAL}
    for name in ["index.html","assets/edition.js","assets/edition.css"]:
        files[name] = (WEB/name).read_bytes()
    files["assets/table-data.js"] = chart_data()
    files["files/verify-prime-table.zip"] = archive(bundle)
    for name in DATA + ["prime-table.pdf"]:
        files["files/"+name] = (NOTE/name).read_bytes()
    for name in ["prime-moments.pdf","scores-251-500.csv"]:
        files["files/"+name] = (ROOT/"research/note-02"/name).read_bytes()
    check_links(files)
    data = archive(files)
    for name,body in files.items():
        path=PREVIEW/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(body)
    RELEASE.parent.mkdir(exist_ok=True)
    RELEASE.write_bytes(data)
    print(f"{len(files)} site files with index.html at root, {len(bundle)} verification files")
    print(RELEASE.relative_to(ROOT),len(data),"bytes")
    print("sha256",hashlib.sha256(data).hexdigest())


if __name__=="__main__":
    build()

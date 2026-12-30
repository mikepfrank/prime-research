"""Build the self-contained third edition locally. No publishing step."""

from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
NOTE = HERE.parent
ROOT = NOTE.parents[1]
sys.path.insert(0, str(ROOT/"scripts"))
from package_site import archive, check_links, require
from export_witness_counts import verify

OLD = ROOT/"releases/prime-spectra-netlify-v2.zip"
DIGEST = "bfb3a59fc4b7a263dc5da6b52616039ad3e5066eb544d17ba83d436cee875633"
NEW = ROOT/"releases/prime-spectra-netlify-v3.zip"
PREVIEW = ROOT/"checks/site-v3"

TASKS = {
    "prime_cover": "cover", "projective_lifts": "lift", "flag_boxes": "box",
    "global_masks": "mask", "sextic_windows": "sextic", "inert_support": "inert",
    "two_tests": "two-test",
    "pole_spectrum": "pole"
}
SCRIPTS = ["check_"+s for s in TASKS]+["export_witness_counts"]
GUIDES = {"04":"which-zeros", "05":"frobenius-and-primes", "06":"how-short-is-a-witness"}


def text_file(path):
    # Canonicalize newlines on checkout, including on Windows.
    return path.read_text(encoding="utf-8").encode("utf-8")


def checks():
    files = {}
    for script in SCRIPTS+["recover_table", "check_shtuka_windows"]:
        name = f"scripts/{script}.py"
        files[name] = text_file(ROOT/name)
    outputs = [name+"-check.txt" for name in [*TASKS.values(), "subset"]]
    for name in outputs+["cells.json"]:
        files["research/note-06/"+name] = text_file(NOTE/name)
    commands = [f"python -B scripts/{s}.py" for s in SCRIPTS]
    files["README.txt"] = ("""Prime spectra / Note 06 / 30 Dec 2026

From this extracted directory use Python 3.11 or later. The first seven
checks use the standard library. For the last two install python-flint
in a virtual environment with

python -m pip install python-flint==0.9.0

Run in the following order, or run just the last one for the subset data.

"""+ "\n".join(commands) + """

Compare stdout with research/note-06/ in this order
"""+ "\n".join(outputs) + """

The last program checks cells.json against a fresh spectral calculation.
It needs no separate zero table. Only after the interval computations
does it compare the counts with trial division. All programs run locally.
Minor differences in printed or rounded bounds can depend on the library
build. The sextic experiment uses floating point for its distribution.

Derivations and scope
https://github.com/mikepfrank/prime-research/tree/main/research/note-06
""").encode("ascii")
    return archive(files)


def content():
    require(sha256(OLD.read_bytes()).hexdigest()==DIGEST, "Check the second edition")
    with ZipFile(OLD) as z:
        files = {name:z.read(name) for name in z.namelist()}
    original = dict(files)
    files["table.html"] = files.pop("index.html")
    files["index.html"] = text_file(HERE/"index.html")
    for name in ("witness.css", "witness.js"):
        files["assets/"+name] = text_file(HERE/name)
    cells = json.loads(text_file(NOTE/"cells.json"))
    verify(cells)
    files["assets/cells.js"] = ("window.witnessCells="+json.dumps(
        cells, separators=(",",":"))+";\n").encode("ascii")
    for no,stem in GUIDES.items():
        files["files/"+stem+".pdf"] = (NOTE.parent/("note-"+no)/"output/pdf"/(stem+".pdf")).read_bytes()
    files["files/verify-witnesses.zip"] = checks()
    files["files/subset-check.txt"] = text_file(NOTE/"subset-check.txt")
    files["files/two-test-check.txt"] = text_file(NOTE/"two-test-check.txt")
    for name,data in original.items():
        require(files["table.html" if name=="index.html" else name]==data, name)
    with redirect_stdout(StringIO()) as log:
        check_links(files)
    print(log.getvalue().replace("two pages","three pages").strip())
    print("Retained every byte of all", len(original), "prior files, with index.html as table.html")
    return files


def build():
    files = content()
    bundle = archive(files)
    for name,data in files.items():
        path = PREVIEW/name
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes(data)
    NEW.write_bytes(bundle)
    print(NEW.name, len(files), "entries", len(bundle), "bytes", sha256(bundle).hexdigest())


if __name__=="__main__":
    build()

"""Replay local evidence and verify the release without invoking the Lean compiler."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

import pymupdf
import yaml

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Run without -O.")

ROOT = Path(__file__).resolve().parent
DIRS = [ROOT / name for name in (
    "1-sweeps", "2-degrees", "3-monoid", "4-lean", "sources", "paper", "release"
)]
SWEEPS, DEGREES, MONOID, LEAN, SOURCES, PAPER, RELEASE = DIRS
UPGRADE = ROOT / "v2_upgrade"
ARCHIVE = RELEASE / "v1-archive"
BUNDLE = RELEASE / "paper-v2-source.zip"
READ_ONLY_DIRS = (SWEEPS, DEGREES, MONOID, LEAN, SOURCES)
SEAL_DIRS = (PAPER, RELEASE, ROOT)
SEAL_TARGETS = {BUNDLE, *(folder / "MANIFEST.sha256" for folder in SEAL_DIRS)}
V1_TITLE = ("Chirality, Low-Energy Additivity, and a Stable Rank-Two Free Submonoid "
            "of Smooth Homotopy Four-Spheres")
V2_TITLE = "Chirality, Normalized Monopole Degrees, and Cancellation in Smooth Four-Manifolds"
SECTIONS = [
    "introduction", "chirality", "additivity", "covers", "lifted", "cancellation",
    "boundaries", "meridians", "verification", "appendix_transport", "appendix_index", "references",
]
AUTHOR = "Haozun Huang"
ORCID = "0009-0001-3656-0400"
REPO = "https://github.com/u5n/exotic-four-sphere-monoid"
PIN = "25d68c071b4859f800ddbe07a3d51f37830104d2"
AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
KERNELS = ("Lean paranoid", "lean4lean", "nanoda", "con-leche", "con-ron", "Lean default")
MIT = "6a0abc31a2105d72a5f569496bc29f81309053cd629e8a464f2afa2c5410a028"
# These v1 hashes are independent of the manifests refreshed by --seal.
LEAN_SHA256 = {
    "algebra.log": "0f49799f9bcba5a780072e21c7e2c2dc2125d1b453442b3c284945c50c25e8a8",
    "algebra.py": "d39ca1ecffe2bec01442ed50ae2451fb7477545efa099e3fc3e992509aa7b5ba",
    "Audit.lean": "c39cda92cb89287985afc23ff1a2654c603cc6e750957bcb2f45fbdacc439cd3",
    "Challenge.lean": "b021a6ebb251b0194f41afcc920ca7a4dbbac49d4cb5701d3c9f7f1e5ae94e54",
    "comparator.json": "74df0f114b4201e9b41ab38970a296de21fccc27e50eb812e64f0128af3a9f44",
    "formalization.yaml": "61445813788266171056d19282ec2c93ea1d488baae6d2bb42b89607866f9445",
    "lake-manifest.json": "173ccb51109495f77b10fd4c507a677a62dbf8ede6e984d6e24de9c6dd9b961c",
    "lakefile.toml": "40a05e2ac095b4d33dd9eb726eb7f82f4888eae25e06caf271db4bece921b300",
    "lean-toolchain": "098e66771dc0db1bb11f2ee26d94fdfd4385f6955e3e3f44431aa87a97c1cd96",
    "LICENSE": "6a0abc31a2105d72a5f569496bc29f81309053cd629e8a464f2afa2c5410a028",
    "MANIFEST.sha256": "bd3ed9c8e479df06991d64b90d04b1cc02112c092aa86cdb9426ce9e0d66aff5",
    "README.md": "d93d846f1e5cd68ba7bd971ca4796eaf2316ce9c717343b2b9a00081ffd6af74",
    "run.log": "8a959ec86788edc35632fb806a27caf07c29ccac8e193a30e10226fb46221958",
    "Solution.lean": "9ae87c1231fde734238983e83c8e2f94dde161722afc30d9701b156aab3ee12e",
    "upstream.log": "e4f121b1a73ea57e419fd38182d7b72dbd6cb0950f290fd4d54714c36c505ed8",
    "upstream.py": "4bb4caa195e366b12808bb5afbacdacfa5f3b1cd5249c8a33abc2dfc1f9f3e97",
    "verify.py": "e45858fae4285d0646196c12bfaa9b851868c7c0c12f72aade50443613727779",
}
LEAN_COMBINED = "7eba2e9a4c24761c969d93af69d5cec45cd2277cc22fbea7bf900a999bcbfb2f"
ARCHIVE_SHA256 = {
    "main-v1.log": "be7f8b641618a321d6b18809dcdf1f240ca96c038e9c23f4038f0a72ebb4977d",
    "main-v1.pdf": "8e6b990efd238fb51a06d6009e874df5e58b0f4d93c3fcae6a70359e7a4ab60e",
    "MANIFEST-v1.sha256": "f835b0c5440e40e2fa9efb1c9f7dbce59a136a160328f92597bf429edef3e57f",
    "paper-MANIFEST-v1.sha256": "b6d80e838740e4f06ca27cf842b7d38f7c543ceb9690c38a078e99192b82f0f0",
    "paper1-source.zip": "c36ef8e085271038c4471c0a466c208230eba13844e0eb31e4f97a394186a7e6",
    "release-MANIFEST-v1.sha256": "249e1eb40f7c0321d9eff47325d10e55df6af3a3d50b3ef22c6c4e2f138af931",
}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    return path.read_text(encoding="utf-8-sig")


def rerun(script, log, *args, pass_lines=None):
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(script), *args],
        cwd=ROOT, capture_output=True, text=True, encoding="utf8"
    )
    if result.returncode or result.stderr:
        raise AssertionError(f"{script.name} failed\n{result.stderr[-1500:]}")
    output = result.stdout.splitlines()
    expected = read(log).splitlines()
    if pass_lines is not None:
        expected = expected[pass_lines]
        assert len(output) == 8 and all(line.startswith("PASS   ") for line in output), script
    assert output and output == expected, (script, "log mismatch")
    label = "PASS lines" if pass_lines is not None else "lines"
    print("REPLAY", script.relative_to(ROOT).as_posix(), len(output), label, flush=True)


def check_locked(folder, expected):
    assert {p.name for p in folder.iterdir()} == set(expected), f"Unexpected inventory in {folder}"
    rows = []
    for name in sorted(expected, key=str.casefold):
        path = folder / name
        assert path.is_file() and not path.is_symlink(), path
        sha = digest(path)
        assert sha == expected[name], f"Changed v1 file: {path.relative_to(ROOT)}"
        rows.append(f"{sha}  {path.relative_to(ROOT).as_posix()}")
    return rows


def check_lean():
    rows = check_locked(LEAN, LEAN_SHA256)
    combined = hashlib.sha256("\n".join(rows).encode("utf8")).hexdigest()
    assert len(rows) == 17 and combined == LEAN_COMBINED, "Lean inventory digest mismatch"
    print("LEAN SHA-256", len(rows), "files including the v1 manifest,", combined.upper())
    log = read(LEAN / "run.log")
    assert "Your solution is okay!" in log and "WARNING: Sandbox disabled" in log
    assert read(LEAN / "lean-toolchain").strip() == "leanprover/lean4:v4.36.0"
    assert "Lean (version 4.36.0," in log
    config = json.loads(read(LEAN / "comparator.json"))
    names = config["theorem_names"]
    assert len(names) == len(set(names)) == 14
    assert set(config["permitted_axioms"]) == AXIOMS and not config["definition_names"]
    assert (config["challenge_module"], config["solution_module"]) == ("Challenge", "Solution")
    for module in ("Challenge", "Solution", "Audit"):
        path = LEAN / (module + ".lean")
        assert f"SHA256 {path.name} {digest(path)}" in log, path.name
        source = read(path)
        assert source.startswith("module\n") and len(source.splitlines()) <= 10_000
        assert not re.search(r"\b(axiom|sorry|admit|sorryAx|unsafe|native_decide|ofReduceBool)\b", source)
        if module == "Audit":
            assert re.findall(r"^#print axioms (\S+)", source, re.M) == names
        else:
            assert "public section\nnamespace Sweep381" in source
            targets = ["Sweep381." + s for s in re.findall(r"^theorem (\w+)", source, re.M)]
            assert sorted(targets) == sorted(names), module
        if module == "Challenge":
            assert path.stat().st_size <= 32 * 1024 and len(source.splitlines()) <= 300
    for name in names:
        hit = re.search("'" + re.escape(name) + r"' depends on axioms: \[([^\]]*)\]", log)
        if hit:
            assert set(hit[1].split(", ")) <= AXIOMS, name
        else:
            assert f"'{name}' does not depend on any axioms" in log.splitlines(), name
    for kernel in KERNELS:
        assert kernel + " kernel accepts the solution" in log, kernel
    for pkg in json.loads(read(LEAN / "lake-manifest.json"))["packages"]:
        assert pkg["name"] + " " + pkg["rev"] in log
    upstream = read(LEAN / "upstream.log")
    assert f"Pin {PIN}" in upstream and "Reachable OAI modules 2616 physical lines 428137" in upstream
    print("LEAN LOG 14 declarations, six acceptances, source hashes, pins and axiom lists match.")
    print("UPSTREAM LOG 2,616 modules in the recorded lexical traversal. No Lean compiler invoked.")
    return [name.split(".")[1] for name in names]


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate and merged YAML keys, including nested ones."""

    def construct_mapping(self, node, deep=False):
        keys = set()
        for key, _ in node.value:
            assert key.tag == "tag:yaml.org,2002:str" and key.value not in keys, key.value
            keys.add(key.value)
        return super().construct_mapping(node, deep)


def check_metadata(originals):
    path = LEAN / "formalization.yaml"
    assert 0 < path.stat().st_size <= 256 * 1024
    doc = yaml.load(read(path), Loader=UniqueLoader)
    assert doc["version"] == "v0.4" and "repository" not in doc
    project = doc["project"]
    for field, limit in (("name", 300), ("description", 10_000)):
        assert isinstance(project[field], str) and 0 < len(project[field].strip()) <= limit
    author = {"name": AUTHOR, "orcid": ORCID}
    assert project["authors"] == [author], "Missing human author or ORCID"
    assert project["responsible_maintainers"] == [dict(author, github="u5n")], "Maintainer mismatch"
    assert project["license"] == "MIT"
    for folder in (ROOT, LEAN):
        licenses = [p for p in folder.iterdir() if re.fullmatch(
            r"(license|licence|copying|unlicense|ofl)(\.(md|markdown|txt))?", p.name, re.I
        )]
        assert licenses == [folder / "LICENSE"] and digest(licenses[0]) == MIT, folder.name
    assert doc["classification"]["arxiv"] == ["math.GT", "math.CO"]
    assert doc["classification"]["msc2020"] == ["20M14", "57R55"]
    assert doc["review"]["status"] == "self-assessed"
    methods = doc["automation"]["methods"]
    assert methods and all(m["method"] and m["tool_setup"] for m in methods)
    assert any(m["method"] == "agent" for m in methods) and doc["automation"]["notes"].strip()
    assert doc["status"]["sorry_count"] == doc["status"]["sorry_in_definitions"] == 0
    assert set(doc["status"]["axioms"]) == AXIOMS
    refs = doc["sources"]
    assert refs and all(r["title"].strip() and r["location"].strip() and
                        r["relationship"] in {"formalizes", "adapts", "background"} and
                        r["type"] in {"paper", "other"} for r in refs)
    assert any(r["title"] == V1_TITLE and r["authors"] == [AUTHOR] and
               r["location"] == REPO + "/blob/main/paper/main.pdf" and
               r["relationship"] == "formalizes" for r in refs)
    expected = {r["url"].replace("raw.githubusercontent.com/openai/math/", "github.com/openai/math/blob/")
                for r in originals if r["file"] in {"F.pdf", "D.pdf", "Y.pdf", "M.pdf"}}
    assert len(expected) == 4 and expected <= {r["location"] for r in refs}
    print("PALOMAR v0.4 local checks passed for human credits, MIT texts, provenance and automation.")


def check_navigation(doc):
    # XeLaTeX uses named destinations for both references and bookmarks.
    destinations = doc.resolve_names()

    def target(link):
        assert link["kind"] in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED), link
        page = link.get("page", -1)
        assert 0 <= page < len(doc), link
        if link["kind"] == pymupdf.LINK_NAMED:
            name = link["nameddest"]
            assert name in destinations and destinations[name]["page"] == page, link
        return page

    toc = doc.get_toc(simple=False)
    headings = [title.split()[0] for level, title, _, _ in toc if level == 1]
    assert headings == ["Title", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "References"], headings
    for _, title, page, link in toc:
        assert target(link) + 1 == page, title
    internal = 0
    for page in doc:
        text = page.get_text()
        assert text.strip() and "??" not in text and "\ufffd" not in text, page.number + 1
        links = page.get_links()
        # get_links can omit an annotation whose destination cannot be resolved.
        annotations = [x for x in page.annot_xrefs() if x[1] == pymupdf.PDF_ANNOT_LINK]
        assert len(links) == len(annotations), f"Unreadable link on page {page.number + 1}"
        for link in links:
            if link["kind"] != pymupdf.LINK_URI:
                target(link)
                internal += 1
    assert internal, "No internal PDF links"
    print(f"NAVIGATION {len(toc)} bookmarks and {internal} internal links resolved.")


def check_paper(names):
    pdf = PAPER / "main.pdf"
    assert pdf.is_file() and pdf.stat().st_size > 0, "Missing or empty paper/main.pdf"
    data = pdf.read_bytes()
    assert data.startswith(b"%PDF-") and data.rstrip().endswith(b"%%EOF"), "Incomplete PDF"
    tex = read(PAPER / "main.tex")
    title = re.search(r"\\newcommand\{\\documenttitle\}\{([^{}]+)\}", tex)[1]
    assert title == V2_TITLE, title
    sections = re.findall(r"\\input\{([^}]+)\}", tex)
    assert sections == SECTIONS, sections
    inputs = ["main.tex"] + [s + ".tex" for s in sections]
    expected = {PAPER / name for name in [*inputs, "main.pdf", "main.log"]}
    assert set(files(PAPER)) - {PAPER / "MANIFEST.sha256"} == expected, "Paper inventory"
    parts = {s: read(PAPER / (s + ".tex")) for s in sections}
    source = "\n".join([tex, *parts.values()])
    assert source.count(r"\begin{mainthm}") == source.count(r"\end{mainthm}") == 7
    theorems = re.findall(r"\\begin\{mainthm\}.*?\\label\{thm:([A-G])\}", parts["introduction"])
    assert theorems == list("ABCDEFG"), theorems
    assert (r"Theorems~\ref{thm:A}--\ref{thm:G} use no result of this appendix."
            in parts["appendix_index"]), "Missing Appendix B independence statement"
    formal = parts["verification"].replace(r"\_", "_")
    assert sorted(re.findall(r"^(\w+) & ", formal, re.M)) == sorted(names), "Incomplete Lean table"
    log = read(PAPER / "main.log")
    problems = re.findall(r"^.*(?:Warning:|Overfull|Underfull|Missing character:|undefined|Error:).*|^!.*",
                          log, re.M | re.I)
    assert not problems, problems
    with pymupdf.open(pdf) as doc:
        pages = len(doc)
        assert doc.is_pdf and not doc.is_repaired and not doc.needs_pass and 40 <= pages <= 50, pages
        assert re.search(rf"^Output written on main\.pdf \({pages} pages(?:, \d+ bytes)?\)\.$",
                         log, re.M), "PDF page count disagrees with XeLaTeX log"
        assert doc.metadata["author"] == AUTHOR and doc.metadata["title"] == title
        assert doc.metadata["keywords"] == re.search(r"pdfkeywords=\{([^{}]+)\}", tex)[1]
        assert ORCID in doc[0].get_text()
        check_navigation(doc)
    print(f"PAPER {pages} pages, sections 1–9, Theorems A–G, independent Appendix B, clean log and PDF.")
    return title, tex, inputs


def check_drafts(title, tex, names):
    metadata = read(RELEASE / "HEXAGON_ZENODO_METADATA.md")
    issue = read(RELEASE / "OAI_MATH_REVISED_ISSUE.md")
    assert title == V2_TITLE and metadata.startswith("# " + title + "\n")
    fields = dict(re.findall(r"^\| ([^|]+) \| (.*?) \|$", metadata, re.M))
    assert "Version 2.0.0" in fields["Resource"] and "(v2.0.0)" in issue.splitlines()[0]
    for value in (AUTHOR, ORCID, REPO):
        assert value in metadata and value in issue
    assert fields["arXiv subjects"] == "math.GT (primary), math.DG (secondary)"
    assert fields["MSC 2020"] == "57R55 (primary), 53C21, 57R57, 20M14"
    assert "Primary 57R55. Secondary 53C21, 57R57, 20M14." in tex
    keywords = fields["Keywords"]
    assert "negative Kähler–Einstein metrics" in keywords
    # The PDF metadata uses ASCII for the accent and the en dash.
    assert keywords.replace("ä", "a").replace("–", "-") == re.search(r"pdfkeywords=\{([^{}]+)\}", tex)[1]
    abstract = metadata.split("## Abstract\n", 1)[1].split("\n## ", 1)[0].strip()
    expected = tex.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0].strip()
    expected = (expected.removeprefix(r"\noindent").lstrip().replace(r'\"a', "ä")
                .replace(r"\#", r"\sharp").replace("---", "—").replace("--", "–"))
    assert abstract == expected, "Draft abstract differs from the TeX abstract"
    assert 0 < len(abstract.split()) <= 250
    declarations = issue.split("| Use | Declarations |", 1)[1]
    assert sorted(re.findall(r"`(\w+)`", declarations)) == sorted(names), "Issue declarations mismatch"
    print(f"DRAFTS {len(abstract.split())} abstract words, bibliographic fields and 14 issue targets.")


def update_file(path, data, seal):
    if seal:
        assert path in SEAL_TARGETS and path.resolve() == path, f"Read-only target: {path}"
    if seal and (not path.is_file() or path.read_bytes() != data):
        assert not path.is_symlink() and (not path.exists() or path.stat().st_nlink == 1), path
        path.write_bytes(data)
    assert path.is_file() and path.read_bytes() == data, path.relative_to(ROOT)


def source_bundle(tex_files, seal):
    check_locked(ARCHIVE, ARCHIVE_SHA256)
    assert not (RELEASE / "paper1-source.zip").exists(), "Superseded bundle outside the v1 archive"
    print("ARCHIVE All six v1 files match their original SHA-256 hashes.")
    # Uncompressed entries keep the archive independent of the installed zlib release.
    source = {name: (PAPER / name).read_bytes() for name in tex_files}
    assert len(source) == 13
    source["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, data in sorted(source.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 22, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_STORED
            archive.writestr(info, data)
    # Compare the complete ZIP, including entry order, timestamps and permissions.
    update_file(BUNDLE, buffer.getvalue(), seal)
    with zipfile.ZipFile(BUNDLE) as archive:
        assert archive.namelist() == sorted(source) and archive.testzip() is None
        assert all(archive.read(name) == data for name, data in source.items())
    print("BUNDLE", BUNDLE.name, "matches all 13 TeX files and LICENSE.")


def records(name):
    return [json.loads(line) for line in read(SOURCES / (name + ".jsonl")).splitlines()]


def check_surveys():
    channels = {"DataCite", "OpenAIRE", "arXiv", "GitHub", "Hexagon", "Lemmata"}
    for name in ("before", "after", "targeted", "closing", "audit-start", "audit-end"):
        rows = records(name)
        ok = [r for r in rows if r.get("status") == 200 and "error" not in r]
        assert {r["channel"] for r in ok} == channels
        assert all(re.fullmatch("[0-9a-f]{64}", r["sha256"]) for r in ok)
        print("SURVEY", name, len(ok), "of", len(rows), "successful, six channels")
    assert sorted(r["url"] for r in records("before")) == sorted(r["url"] for r in records("after"))
    closing = {r["url"]: r for r in records("closing") + records("retry")}
    assert set(closing) == {r["url"] for r in records("before")}
    assert all(r["status"] == 200 and "error" not in r for r in closing.values())
    print("CLOSING with retry", len(closing), "of", len(records("before")), "original URLs successful")
    assert len(records("heads")) == 5 and all(r["same_as_connector"] for r in records("heads"))
    current = {}
    for name in ("audit-start", "audit-end", "audit-retry"):
        for row in records(name):
            if row.get("status") == 200 and "error" not in row:
                current[row["url"]] = row
    assert set(closing) == set(current)
    for url, row in current.items():
        before = closing[url]
        assert row.get("head") == before.get("head")
        assert sorted(map(str, row.get("items", []))) == sorted(map(str, before.get("items", [])))
    heads = json.loads(read(SOURCES / "audit-github.json"))["heads"]
    github = {r["repo"]: r["sha"] for r in heads}
    git = {r["repo"]: r["sha"] for r in records("audit-heads")}
    rest = {r["key"]: r["head"] for r in records("audit-start") if r["key"] in github}
    assert len(github) == 5 and github == git == rest and github["openai/math"] == PIN
    print("FOLLOW-UP", len(current), "archived URL samples agree after retries, five heads match.")


def files(folder):
    found = []
    for base, children, names in os.walk(folder):
        here = Path(base)
        children[:] = [child for child in children
                       if child not in {".git", ".lake", "__pycache__"}
                       and here / child not in {PAPER / ".build", PAPER / "fc"}]
        for name in children + names:
            assert not (here / name).is_symlink(), here / name
        found.extend(here / name for name in names)
    # Keep the original Windows manifest ordering when checking on other systems.
    return sorted(found, key=lambda p: p.relative_to(folder).as_posix().casefold())


def check_links(seal):
    documents = local_links = 0
    for path in files(ROOT):
        if path.suffix.lower() != ".md":
            continue
        documents += 1
        md = read(path)
        assert md.count(r"\[") == md.count(r"\]"), path.name
        for ref in re.findall(r"\]\(([^)]+)\)", md):
            if ref.startswith(("https://", "http://", "#")):
                continue
            link = (path.parent / ref.split("#")[0]).resolve()
            local_links += 1
            if seal and link.name == "MANIFEST.sha256" and link in SEAL_TARGETS:
                continue
            assert link.is_relative_to(ROOT) and link.is_file(), (path.relative_to(ROOT), ref)
    print(f"LINKS {local_links} local references in {documents} Markdown files.")


def manifest(folder, seal):
    target = folder / "MANIFEST.sha256"
    other = [p for p in files(folder) if p != target]
    if folder in DIRS:
        assert len(other) + 1 <= 25, folder
    text = "".join(digest(p) + "  " + p.relative_to(folder).as_posix() + "\n" for p in other)
    update_file(target, text.encode("utf8"), seal)
    print("SEALED" if seal else "MATCH", folder.relative_to(ROOT).as_posix(), len(other), "hashed files")


def check_original_manifests():
    # Even a self-consistent replacement manifest must match the archived v1 receipt.
    receipt = ARCHIVE / "MANIFEST-v1.sha256"
    assert digest(receipt) == ARCHIVE_SHA256[receipt.name], "Changed v1 root receipt"
    original = {name: sha for sha, name in (line.split("  ", 1) for line in read(receipt).splitlines())}
    for folder in READ_ONLY_DIRS:
        path = folder / "MANIFEST.sha256"
        assert digest(path) == original[path.relative_to(ROOT).as_posix()], path
        manifest(folder, False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seal", action="store_true",
                        help="Refresh only the v2 source ZIP and the paper, release and root manifests.")
    parser.add_argument("--cache", type=Path,
                        help="Optional original-source audit with the original files and source-tree checkout.")
    parser.add_argument("--tex-root", type=Path,
                        help="Directory of normalized preprint inputs for --cache. Default is CACHE/post722_raw.")
    args = parser.parse_args()
    if args.tex_root and not args.cache:
        parser.error("--tex-root requires --cache")
    check_original_manifests()
    originals = json.loads(read(SOURCES / "originals.json"))
    assert len(originals) == 11 and sum(r.get("pages", 0) for r in originals) == 480
    names = check_lean()
    title, tex, inputs = check_paper(names)
    check_metadata(originals)
    check_drafts(title, tex, names)
    for folder in (SWEEPS, DEGREES, MONOID):
        rerun(folder / "check.py", folder / "run.log")
    for folder, name in ((DEGREES, "affine"), (MONOID, "orientation"), (LEAN, "algebra")):
        rerun(folder / (name + ".py"), folder / (name + ".log"))
    # The combined verification log starts with a timestamp and a v1 receipt check.
    rerun(UPGRADE / "scripts/algebra.py", UPGRADE / "logs/verification.log", pass_lines=slice(2, 10))
    if args.cache:
        cache = args.cache.resolve()
        for row in originals:
            assert digest(cache / row["file"]) == row["sha256"], row["file"]
        print("ORIGINALS", len(originals), "files checked against the local cache")
        rerun(LEAN / "upstream.py", LEAN / "upstream.log", str(cache / "source-tree"))
        raw = args.tex_root.resolve() if args.tex_root else cache / "post722_raw"
        rerun(SOURCES / "check_tex.py", SOURCES / "tex.log", str(cache), str(raw))
    check_surveys()
    source_bundle(inputs, args.seal)
    check_links(args.seal)
    for folder in SEAL_DIRS:
        manifest(folder, args.seal)
    print("PASS. Offline checks, recorded evidence, manuscript, metadata, local links and SHA-256 manifests.")


if __name__ == "__main__":
    main()

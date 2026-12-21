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
AUTHOR = "Haozun Huang"
ORCID = "0009-0001-3656-0400"
REPO = "https://github.com/u5n/exotic-four-sphere-monoid"
PIN = "25d68c071b4859f800ddbe07a3d51f37830104d2"
AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
KERNELS = ("Lean paranoid", "lean4lean", "nanoda", "con-leche", "con-ron", "Lean default")
# A new recorded run must be reviewed explicitly, even when resealing the release.
EVIDENCE = {
    "run.log": "8a959ec86788edc35632fb806a27caf07c29ccac8e193a30e10226fb46221958",
    "upstream.log": "e4f121b1a73ea57e419fd38182d7b72dbd6cb0950f290fd4d54714c36c505ed8",
    "comparator.json": "74df0f114b4201e9b41ab38970a296de21fccc27e50eb812e64f0128af3a9f44",
}
MIT = "6a0abc31a2105d72a5f569496bc29f81309053cd629e8a464f2afa2c5410a028"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    return path.read_text(encoding="utf-8-sig")


def rerun(script, log, *args):
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(script), *args],
        cwd=ROOT, capture_output=True, text=True, encoding="utf8"
    )
    if result.returncode or result.stderr:
        raise AssertionError(f"{script.name} failed\n{result.stderr[-1500:]}")
    output = result.stdout.splitlines()
    assert output and output == read(log).splitlines(), (script.name, "log mismatch")
    print("REPLAY", script.relative_to(ROOT).as_posix(), len(output), "lines", flush=True)


def check_lean():
    for name, sha in EVIDENCE.items():
        assert digest(LEAN / name) == sha, f"Changed recorded evidence in {name}"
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


def check_metadata(title, originals):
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
    assert any(r["title"] == title and r["authors"] == [AUTHOR] and
               r["location"] == REPO + "/blob/main/paper/main.pdf" and
               r["relationship"] == "formalizes" for r in refs)
    expected = {r["url"].replace("raw.githubusercontent.com/openai/math/", "github.com/openai/math/blob/")
                for r in originals if r["file"] in {"F.pdf", "D.pdf", "Y.pdf", "M.pdf"}}
    assert len(expected) == 4 and expected <= {r["location"] for r in refs}
    print("PALOMAR v0.4 local checks passed for human credits, MIT texts, provenance and automation.")


def check_paper(names):
    pdf = PAPER / "main.pdf"
    assert pdf.is_file() and pdf.stat().st_size > 0, "Missing or empty paper/main.pdf"
    data = pdf.read_bytes()
    assert data.startswith(b"%PDF-") and data.rstrip().endswith(b"%%EOF"), "Incomplete PDF"
    tex = read(PAPER / "main.tex")
    title = re.search(r"\\newcommand\{\\documenttitle\}\{([^{}]+)\}", tex)[1]
    sections = re.findall(r"\\input\{([^}]+)\}", tex)
    assert sections == ["introduction", "stabilizers", "curvature", "additivity", "applications",
                        "collisions", "verification", "appendix", "references"]
    parts = {s: read(PAPER / (s + ".tex")) for s in sections}
    assert parts["introduction"].count(r"\begin{mainthm}") == 4
    assert "Theorems A--D and their applications use no result of this appendix" in parts["appendix"]
    formal = parts["verification"].replace(r"\_", "_")
    assert all("\n" + name + " & " in formal for name in names), "Incomplete Lean table"
    log = read(PAPER / "main.log")
    problems = re.findall(r"^.*(?:Warning:|Overfull|Underfull|Missing character:|undefined).*|^!.*", log, re.M)
    assert not problems, problems
    with pymupdf.open(pdf) as doc:
        pages = len(doc)
        assert not doc.is_repaired and 24 <= pages <= 36 and f"({pages} pages," in log
        assert doc.metadata["author"] == AUTHOR and doc.metadata["title"] == title
        assert ORCID in doc[0].get_text()
        headings = [item[1].split()[0] for item in doc.get_toc() if item[0] == 1]
        assert headings == ["Title", "1", "2", "3", "4", "5", "6", "7", "A", "References"]
        for page in doc:
            text = page.get_text()
            assert text.strip() and "??" not in text, page.number + 1
            assert all(0 <= link["page"] < pages for link in page.get_links()
                       if link["kind"] == pymupdf.LINK_GOTO), page.number + 1
    print(f"PAPER {pages} pages, sections 1–7, independent Appendix A, clean log and PDF navigation.")
    return title, tex, ["main.tex"] + [s + ".tex" for s in sections]


def check_bibliography(title, tex):
    metadata = read(RELEASE / "HEXAGON_ZENODO_METADATA.md")
    assert metadata.startswith("# " + title + "\n")
    for value in (AUTHOR, ORCID, REPO):
        assert value in metadata
    assert all(c in metadata for c in ("math.GT", "math.DG", "57R55", "53C21", "57R57", "20M14"))
    abstract = metadata.split("## Abstract\n", 1)[1].split("\n## ", 1)[0].strip()
    expected = tex.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0].strip()
    expected = expected.removeprefix(r"\noindent ").replace(r"\(", "$").replace(r"\)", "$").replace("--", "–")
    assert abstract == expected and 0 < len(abstract.split()) <= 250
    print(f"METADATA {len(abstract.split())} abstract words and matching bibliographic fields.")


def update_file(path, data, seal):
    if seal and (not path.is_file() or path.read_bytes() != data):
        assert not path.is_symlink(), path
        path.write_bytes(data)
    assert path.is_file() and path.read_bytes() == data, path.relative_to(ROOT)


def source_bundle(tex_files, seal):
    # Uncompressed entries keep the archive independent of the installed zlib release.
    source = {name: (PAPER / name).read_bytes() for name in tex_files}
    source["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    target = RELEASE / "paper1-source.zip"
    if seal:
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            for name, data in sorted(source.items()):
                info = zipfile.ZipInfo(name, date_time=(2026, 12, 22, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data)
        update_file(target, buffer.getvalue(), True)
    with zipfile.ZipFile(target) as archive:
        assert sorted(archive.namelist()) == sorted(source) and archive.testzip() is None
        assert all(archive.read(name) == data for name, data in source.items())
    print("BUNDLE Paper-only sources match all ten TeX files and LICENSE.")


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
    return sorted(found)


def check_links(seal):
    for path in files(ROOT):
        if path.suffix != ".md":
            continue
        md = read(path)
        assert md.count(r"\[") == md.count(r"\]"), path.name
        for ref in re.findall(r"\]\(([^)]+)\)", md):
            if ref.startswith(("https://", "http://", "#")):
                continue
            link = (path.parent / ref.split("#")[0]).resolve()
            if seal and link.name == "MANIFEST.sha256" and link.parent in [ROOT, *DIRS]:
                continue
            assert link.is_relative_to(ROOT) and link.is_file(), (path.name, ref)


def manifest(folder, seal):
    target = folder / "MANIFEST.sha256"
    other = [p for p in files(folder) if p != target]
    if folder in DIRS:
        assert len(other) + 1 <= 25, folder
    text = "".join(digest(p) + "  " + p.relative_to(folder).as_posix() + "\n" for p in other)
    update_file(target, text.encode("utf8"), seal)
    print("SEALED" if seal else "MATCH", folder.relative_to(ROOT).as_posix(), len(other), "hashed files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seal", action="store_true",
                        help="Refresh the paper-only TeX archive and checksum manifests after validation.")
    parser.add_argument("--cache", type=Path,
                        help="Optional original-source audit with the original files and source-tree checkout.")
    parser.add_argument("--tex-root", type=Path,
                        help="Directory of normalized preprint inputs for --cache. Default is CACHE/post722_raw.")
    args = parser.parse_args()
    if args.tex_root and not args.cache:
        parser.error("--tex-root requires --cache")
    originals = json.loads(read(SOURCES / "originals.json"))
    assert len(originals) == 11 and sum(r.get("pages", 0) for r in originals) == 480
    names = check_lean()
    title, tex, inputs = check_paper(names)
    check_metadata(title, originals)
    check_bibliography(title, tex)
    for folder in (SWEEPS, DEGREES, MONOID):
        rerun(folder / "check.py", folder / "run.log")
    for folder, name in ((DEGREES, "affine"), (MONOID, "orientation"), (LEAN, "algebra")):
        rerun(folder / (name + ".py"), folder / (name + ".log"))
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
    for folder in [*DIRS, ROOT]:
        manifest(folder, args.seal)
    print("PASS. Offline checks, recorded evidence, manuscript, metadata, local links and SHA-256 manifests.")


if __name__ == "__main__":
    main()

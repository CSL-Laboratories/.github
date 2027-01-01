"""Hygiene checks for the public organization profile and community health files.

Standard library only. Run: python -m unittest discover -s tests -p "test_*.py"

Every file is scanned as text unless its suffix is in BINARY, and every host, email
address, GitHub owner, and organization repository must be on an allowlist, so anything new fails
until it is reviewed. Forbidden words are spelled with a one-letter character class,
and bad samples are built from pieces, so that this file passes its own scan.
"""

import os
import posixpath
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = "profile/README.md"
BINARY = {".png"}
SKIP = {".git", "__pycache__"}
MAX_LINES = 800

REQUIRED = {
    PROFILE: ("# CSL Laboratories", "## Projects", "## Recursion", "## Working with us"),
    "SECURITY.md": ("# Security Policy", "## Reporting a Vulnerability", "## What to Include",
                    "## Response Targets", "## Scope", "## Safe Harbor"),
    "CONTRIBUTING.md": ("# Contributing", "## Reporting Issues", "## Pull Requests", "## Tests",
                        "## File Hygiene", "## Licensing"),
    "CODE_OF_CONDUCT.md": ("# Contributor Covenant Code of Conduct", "## Our Pledge",
                           "## Our Standards", "## Enforcement", "## Attribution"),
}
ALLOWED = {
    "email": {"security@csl-laboratories.com", "conduct@csl-laboratories.com"},
    "host": {"csl-laboratories.com", "github.com", "www.apache.org",
             "www.contributor-covenant.org"},
    "github owner": {"csl-laboratories", "mozilla"},
    "repository": {"recursion", "ai-investment-cockpit", ".github"},
}
FIND = {
    "email": re.compile(r"[\w.%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+", re.I),
    "host": re.compile(r"https?://([^/\s\"'<>()\[\]]+)", re.I),
    "github owner": re.compile(r"github\.com[/:]([\w.-]+)", re.I),
    "repository": re.compile(r"CSL-Laboratories/([\w.-]+)", re.I),
}
FORBIDDEN = {
    "private repository": re.compile(
        r"csl-researc[h]|liaison-alignmen[t]|recursion-plugi[n]-|recursion-registr[y]"
        r"|csl-sit[e]|marketplac[e]", re.I),
    "local path": re.compile(r"\b[a-z]:[\\/](?!/)|/(?:Users|home|root)/|file:/[/]", re.I),
    "machine name": re.compile(
        r"\b(?:desktop|laptop|win)-(?=[a-z]*\d)[a-z0-9]{6,}\b|\blocalhos[t]\b"
        r"|\b[\w-]+\.(?:local|lan|internal|corp)\b|\b\d{1,3}(?:\.\d{1,3}){3}\b", re.I),
    "secret": re.compile(
        r"\b(?:gh[opsur]_|github_pat_|sk-|xox[abp]-|AKIA)[\w-]{12,}|BEGIN [A-Z ]*PRIVATE KE[Y]"),
    "internal marker": re.compile(
        r"\bCSL-\d+\b|</?system\b|system-reminde[r]|\bsubagen[t]|\bworktre[e]|release-ba[r]\b"
        r"|owner sign-of[f]|standing rule[s]|as an ai (?:language )?mode[l]"
        r"|\bTOD[O]\b|\bFIXM[E]\b|\bTB[D]\b", re.I),
}
REFERENCE = re.compile(
    r"\]\(\s*<?([^)\s>]+)|\b(?:src|href)\s*=\s*[\"']?([^\"'\s>]+)|^\[[^\]]+\]:\s*(\S+)", re.I | re.M)


def repo_files(root):
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in sorted(names):
            if name not in SKIP:  # In a linked checkout, .git is a file.
                yield (Path(folder) / name).relative_to(root).as_posix()


def text_problems(data):
    """Return the problems in one file's bytes, each starting with its kind."""
    found = []
    if b"\r" in data:
        found.append("line ending: CR byte")
    if re.search(rb"[^\t\n\r\x20-\x7e]", data):
        found.append("ascii: byte outside printable 7-bit ASCII")
    if len(data.splitlines()) > MAX_LINES:
        found.append(f"length: more than {MAX_LINES} lines")
    text = data.decode("latin-1")
    for kind, pattern in FIND.items():
        for value in pattern.findall(text):
            if value.lower().rstrip(".,;:") not in ALLOWED[kind]:
                found.append(f"{kind}: not on the allowlist: {value}")
    for kind, pattern in FORBIDDEN.items():
        found.extend(f"{kind}: {match.group()}" for match in pattern.finditer(text))
    return found


def reference_problems(name, text, files):
    """Check relative references by exact name, so case matters on every system."""
    found = []
    for groups in REFERENCE.findall(text):
        target = "".join(groups)
        if re.match(r"https:/[/]|mailto:|#", target, re.I):
            continue
        path = posixpath.normpath(posixpath.join(posixpath.dirname(name), target.split("#")[0]))
        if path not in files:
            found.append(f"reference: {target} does not exist")
    return found


def audit(root):
    files = set(repo_files(root))
    found = [f"{name}: missing: required file" for name in REQUIRED if name not in files]
    for name in sorted(files):
        if Path(name).suffix.lower() in BINARY:
            continue
        data = (Path(root) / name).read_bytes()
        text = data.decode("latin-1")
        problems = text_problems(data)
        if name.lower().endswith(".md"):
            problems += reference_problems(name, text, files)
        lines = text.splitlines()
        problems += [f"heading: missing {h}" for h in REQUIRED.get(name, ()) if h not in lines]
        found.extend(f"{name}: {problem}" for problem in problems)
    return found


class RepositoryTest(unittest.TestCase):
    def test_repository_is_clean(self):
        self.assertEqual([], audit(ROOT))

    def test_scan_covers_required_files_and_itself(self):
        self.assertLessEqual({*REQUIRED, "tests/" + Path(__file__).name}, set(repo_files(ROOT)))

    def test_profile_shows_the_banner(self):
        self.assertIn('src="./csl-banner.png"', (ROOT / PROFILE).read_text(encoding="ascii"))


class DetectionTest(unittest.TestCase):
    """Start from a clean synthetic repository, break one thing, expect that problem."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name, headings in REQUIRED.items():
            self.write(name, "\n".join(headings) + "\n")
        self.write("profile/banner.png", b"\x89PNG\r\n")
        self.assertEqual([], audit(self.root))

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))

    def assert_caught(self, kind, content, name="note.txt"):
        with self.subTest(kind=kind, content=content[:60]):
            self.write(name, content)
            self.assertTrue([p for p in audit(self.root) if p.startswith(f"{name}: {kind}: ")])

    def test_bytes_and_length(self):
        self.assert_caught("ascii", "\u00a9 2026\n")
        self.assert_caught("ascii", b"a\x00b\n")
        self.assert_caught("ascii", "\u2014\n", name="no_suffix")
        self.assert_caught("line ending", "one\r\ntwo\r\n")
        self.assert_caught("length", "x\n" * (MAX_LINES + 1))
        self.assertEqual([], text_problems(b"x\n" * MAX_LINES))

    def test_leaks(self):
        org = "https://github.com/CSL-Laboratories/"
        samples = {
            "email": ["someone" + "@example.com", "first.last" + "@csl-laboratories.com"],
            "host": ["https:" + "//example.com/x", "http:" + "//user:pw" + "@git" + "hub.com/x"],
            "github owner": ["https://github.com" + "/someone"],
            "repository": [org + "unreviewed", "git clone CSL-Laboratories" + "/other.git"],
            "private repository": [org + part + end for part, end in (
                ("csl-", "research"), ("liaison-", "alignment"), ("recursion-", "plugin-x"),
                ("recursion-", "registry"), ("csl-", "site"), ("market", "place"))],
            "local path": ["C:" + "\\work", "d:" + "/work", "/Us" + "ers/a", "/ho" + "me/a",
                           "file:" + "//share"],
            "machine name": ["DESKTOP-" + "AB12CD3", "local" + "host", "build." + "internal",
                             "10.0" + ".0.1"],
            "secret": ["ghp" + "_" + "a1" * 18, "BEGIN RSA PRIVATE" + " KEY"],
            "internal marker": ["CSL-" + "123", "<sys" + "tem>", "TO" + "DO", "sub" + "agents",
                                "work" + "tree", "Owner sign" + "-off", "release" + "-bar",
                                "system-" + "reminder", "standing" + " rules", "FIX" + "ME",
                                "TB" + "D", "as an AI " + "model"],
        }
        for kind, texts in samples.items():
            for text in texts:
                self.assert_caught(kind, text + "\n")

    def test_references(self):
        for text in ('<img src="./missing.png">', "![x](./Banner.png)", "[x](../../outside.md)",
                     "[x](/profile/banner.png)", "[x]: gone.md"):
            self.assert_caught("reference", text + "\n", name="profile/extra.md")
        self.write("profile/extra.md", '<img src="./banner.png"> [x](../SECURITY.md#scope)\n')
        self.assertEqual([], audit(self.root))

    def test_required_files_and_headings(self):
        for name, headings in REQUIRED.items():
            for heading in headings:
                rest = "\n".join(h for h in headings if h != heading)
                self.assert_caught("heading", rest + "\n", name=name)
            (self.root / name).unlink()
            self.assertIn(f"{name}: missing: required file", audit(self.root))

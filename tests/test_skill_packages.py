"""Check that skill resources are available when copied to another project."""

from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
LINK = re.compile(r"\]\(([^\s)]+)\)")
RESOURCE = re.compile(r"`((?:\.{1,2}/)*(?:references|resources|scripts|templates|data|assets)/[^\s`]+)`")


def local_links(document):
    """Collect links and inline resource paths outside fenced examples."""
    fence = None
    for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            token, suffix = marker.groups()
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not suffix.strip():
                fence = None
            continue
        if fence:
            continue
        for target in set(LINK.findall(line)) | set(RESOURCE.findall(line)):
            url = urlsplit(target)
            if not url.scheme and not url.netloc and url.path:
                yield number, unquote(url.path)


class SkillPackageTests(unittest.TestCase):
    def test_catalog_lists_every_package(self):
        catalog = (ROOT / "docs" / "04_SKILLS_CATALOG.md").read_text(encoding="utf-8")
        listed = re.findall(r"\.agents/skills/([^/]+)/SKILL\.md", catalog)
        expected = {file.parent.name for file in SKILLS.glob("*/SKILL.md")}
        self.assertCountEqual(listed, expected)

    def test_resources_resolve_inside_their_package(self):
        for entry in sorted(SKILLS.glob("*/SKILL.md")):
            package = entry.parent.resolve()
            for document in sorted(package.rglob("*.md")):
                for line, path in local_links(document):
                    with self.subTest(document=document.relative_to(ROOT), line=line, path=path):
                        target = (document.parent / path).resolve()
                        self.assertIn(package, (target, *target.parents))
                        self.assertTrue(target.exists(), f"Missing resource: {target}")


class StylesheetLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "link" and attributes.get("rel") == "stylesheet":
            self.hrefs.append(attributes["href"])


class SlidePortabilityTests(unittest.TestCase):
    def test_deck_links_tokens_from_an_isolated_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            package = project / "skills" / "design-system"
            shutil.copytree(SKILLS / "design-system", package)
            stylesheet = project / "ui" / "brand tokens.css"
            stylesheet.parent.mkdir()
            stylesheet.write_text(":root { --color-primary: #14624f; }", encoding="utf-8")
            output = project / "reports" / "slides" / "demo.html"
            command = [
                sys.executable, str(package / "scripts" / "generate-slide.py"), "--demo",
                "--output", str(output), "--tokens-css",
            ]
            missing = subprocess.run(command + ["missing.css"], cwd=project, capture_output=True, text=True)
            self.assertNotEqual(missing.returncode, 0)
            self.assertFalse(output.exists())

            subprocess.run(command + [str(stylesheet)], cwd=project, check=True, capture_output=True, text=True)
            parser = StylesheetLinks()
            parser.feed(output.read_text(encoding="utf-8"))
            local = [href for href in parser.hrefs if not urlsplit(href).scheme]
            self.assertEqual(local, ["../../ui/brand%20tokens.css"])
            self.assertEqual((output.parent / unquote(local[0])).resolve(), stylesheet.resolve())


class MorphExampleTests(unittest.TestCase):
    def test_examples_are_readable_powerpoint_packages(self):
        examples = sorted((SKILLS / "morph-ppt" / "reference" / "styles").rglob("*.pptx"))
        self.assertTrue(examples, "The Morph package must contain examples.")
        for path in examples:
            with self.subTest(path=path.relative_to(ROOT)), ZipFile(path) as deck:
                self.assertIsNone(deck.testzip())
                self.assertIn("[Content_Types].xml", deck.namelist())
                ElementTree.fromstring(deck.read("ppt/presentation.xml"))
                slides = [
                    name for name in deck.namelist()
                    if name.startswith("ppt/slides/slide") and name.endswith(".xml")
                ]
                self.assertTrue(slides)
                for slide in slides:
                    ElementTree.fromstring(deck.read(slide))


if __name__ == "__main__":
    unittest.main()

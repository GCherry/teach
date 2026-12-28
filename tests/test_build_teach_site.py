"""Tests for bin/build-teach-site.py static site generation."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parent.parent / "bin" / "build-teach-site.py"
SPEC = importlib.util.spec_from_file_location("build_teach_site", MODULE_PATH)
assert SPEC and SPEC.loader
BUILD_MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILD_MOD)


class BuildTeachSiteTests(unittest.TestCase):
    def _seed_course(self, root: Path, slug: str, title: str) -> None:
        course = root / "courses" / slug
        (course / "assets").mkdir(parents=True)
        (course / "lessons").mkdir()
        (course / "reference").mkdir()
        (course / "learning-records").mkdir()

        (course / "assets" / "style.css").write_text("body { color: #fff; }", encoding="utf-8")
        (course / "assets" / "quiz.js").write_text("console.log('ok');", encoding="utf-8")
        (course / "MISSION.md").write_text(f"# Mission: {title}\n\n## Why\nLearn {title}.\n", encoding="utf-8")
        (course / "RESOURCES.md").write_text(
            "# Resources\n\n- [Primary Doc](https://example.com)\n", encoding="utf-8"
        )
        (course / "learning-records" / "0001-baseline.md").write_text(
            "# Baseline Established\n\nReady for lesson 1.\n", encoding="utf-8"
        )
        (course / "lessons" / "0001-intro.html").write_text(
            '<html><body><h1>Intro</h1><a href="../MISSION.md">Mission</a>'
            '<a href="../RESOURCES.md">Resources</a>'
            '<a href="https://example.com/spec.md">External</a></body></html>',
            encoding="utf-8",
        )
        (course / "reference" / "0001-sheet.html").write_text(
            '<html><body><h1>Sheet</h1><a href="../MISSION.md">Mission</a></body></html>',
            encoding="utf-8",
        )

    def test_multi_course_build_preserves_sources_and_rewrites_md_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            out = Path(tmp) / "dist"
            self._seed_course(root, "ai-software-factory", "AI Software Factory")
            self._seed_course(root, "systems-design", "Systems Design")

            mission_before = (root / "courses" / "ai-software-factory" / "MISSION.md").read_text(encoding="utf-8")
            summaries = BUILD_MOD.build_site(root, out)

            self.assertEqual(len(summaries), 2)
            self.assertTrue((out / "index.html").is_file())
            portal_html = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn("AI Software Factory", portal_html)
            self.assertIn("Systems Design", portal_html)

            # Rendered markdown pages exist
            self.assertTrue((out / "courses" / "ai-software-factory" / "MISSION.html").is_file())
            self.assertTrue((out / "courses" / "ai-software-factory" / "RESOURCES.html").is_file())
            self.assertTrue(
                (out / "courses" / "ai-software-factory" / "learning-records" / "0001-baseline.html").is_file()
            )

            # Relative .md links rewritten to .html; external links untouched
            lesson_html = (out / "courses" / "ai-software-factory" / "lessons" / "0001-intro.html").read_text(
                encoding="utf-8"
            )
            self.assertIn('href="../MISSION.html"', lesson_html)
            self.assertIn('href="../RESOURCES.html"', lesson_html)
            self.assertIn('href="https://example.com/spec.md"', lesson_html)

            # Source markdown untouched
            mission_after = (root / "courses" / "ai-software-factory" / "MISSION.md").read_text(encoding="utf-8")
            self.assertEqual(mission_before, mission_after)

    def test_scaffolded_course_without_lessons_or_references_builds_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            out = Path(tmp) / "dist"
            course = root / "courses" / "cloud-security-architecture"
            (course / "assets").mkdir(parents=True)
            (course / "learning-records").mkdir()

            (course / "assets" / "style.css").write_text("body { color: #fff; }", encoding="utf-8")
            (course / "assets" / "quiz.js").write_text("console.log('ok');", encoding="utf-8")
            mission_src = "# Mission: Zero-Trust Cloud Security Architecture\n\n## Why\n$0 local-first labs.\n"
            (course / "MISSION.md").write_text(mission_src, encoding="utf-8")
            (course / "RESOURCES.md").write_text("# Resources\n\n- [CAH](https://example.com)\n", encoding="utf-8")
            (course / "NOTES.md").write_text("# Learner Preferences\n\n- Local-first.\n", encoding="utf-8")
            (course / "learning-records" / "0001-baseline.md").write_text(
                "# Baseline Established\n\nReady for Phase 1.\n", encoding="utf-8"
            )

            summaries = BUILD_MOD.build_site(root, out)

            self.assertEqual(len(summaries), 1)
            self.assertEqual(summaries[0]["lessons"], [])
            self.assertEqual(summaries[0]["references"], [])
            self.assertEqual(len(summaries[0]["records"]), 1)

            course_out = out / "courses" / "cloud-security-architecture"
            for rendered in (
                course_out / "index.html",
                course_out / "MISSION.html",
                course_out / "RESOURCES.html",
                course_out / "NOTES.html",
                course_out / "learning-records" / "0001-baseline.html",
            ):
                self.assertTrue(rendered.is_file(), f"Missing rendered output: {rendered}")

            portal_html = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn('href="courses/cloud-security-architecture/index.html"', portal_html)
            self.assertEqual((course / "MISSION.md").read_text(encoding="utf-8"), mission_src)

    def test_html_title_with_entity_does_not_double_escape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            out = Path(tmp) / "dist"
            self._seed_course(root, "cloud-security-architecture", "Zero-Trust Cloud Security Architecture")
            ref_path = root / "courses" / "cloud-security-architecture" / "reference" / "0003-boundaries.html"
            ref_path.write_text(
                "<html><body><h1>STRIDE, MITRE ATT&amp;CK, and MITRE ATLAS Boundary Checklist</h1></body></html>",
                encoding="utf-8",
            )

            BUILD_MOD.build_site(root, out)

            course_index = (out / "courses" / "cloud-security-architecture" / "index.html").read_text(encoding="utf-8")
            self.assertIn("STRIDE, MITRE ATT&amp;CK, and MITRE ATLAS Boundary Checklist", course_index)
            self.assertNotIn("&amp;amp;", course_index)


if __name__ == "__main__":
    unittest.main()

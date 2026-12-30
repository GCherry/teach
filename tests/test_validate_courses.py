"""Tests for bin/validate-courses.py course integrity and hygiene validator."""

from __future__ import annotations

import importlib.util
import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MODULE_PATH = REPO_ROOT / "bin" / "validate-courses.py"
BUILD_MODULE_PATH = REPO_ROOT / "bin" / "build-teach-site.py"

BUILD_SPEC = importlib.util.spec_from_file_location("build_teach_site", BUILD_MODULE_PATH)
assert BUILD_SPEC and BUILD_SPEC.loader
BUILD_MOD = importlib.util.module_from_spec(BUILD_SPEC)
BUILD_SPEC.loader.exec_module(BUILD_MOD)


def _load_validator():
    spec = importlib.util.spec_from_file_location("validate_courses", MODULE_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _seed_valid_repo(root: Path, *, slug: str = "demo-course") -> Path:
    course = root / "courses" / slug
    (course / "assets").mkdir(parents=True)
    (course / "lessons").mkdir()
    (course / "reference").mkdir()
    (course / "learning-records").mkdir()

    (course / "assets" / "style.css").write_text("body { color: #fff; }\n", encoding="utf-8")
    (course / "assets" / "quiz.js").write_text("console.log('ok');\n", encoding="utf-8")
    (course / "MISSION.md").write_text("# Mission: Demo Course\n\nLearn cleanly.\n", encoding="utf-8")
    (course / "RESOURCES.md").write_text("# Resources\n\n- [Doc](https://example.com)\n", encoding="utf-8")
    (course / "learning-records" / "0001-baseline.md").write_text(
        "# Baseline\n\nReady for Lesson 0001.\n", encoding="utf-8"
    )
    (course / "reference" / "0001-sheet.html").write_text(
        """<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><link rel="stylesheet" href="../assets/style.css"></head>
<body>
  <h1 id="top">Reference Sheet 0001</h1>
  <a href="../MISSION.md">Mission</a>
  <a href="../lessons/0001-intro.html#quiz">Quiz</a>
  <script src="../assets/quiz.js"></script>
</body>
</html>
""",
        encoding="utf-8",
    )
    (course / "lessons" / "0001-intro.html").write_text(
        """<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><link rel="stylesheet" href="../assets/style.css"></head>
<body>
  <h1 id="top">Lesson 0001</h1>
  <a href="#quiz">Jump to quiz</a>
  <a href="../reference/0001-sheet.html#top">Ref 0001</a>
  <select data-expected="a">
    <option value="">-- Choose --</option>
    <option value="a">Alpha option</option>
    <option value="b">Beta option</option>
  </select>
  <section id="quiz" data-quiz>
    <div data-question>
      <button class="quiz-option" type="button" data-correct="true">One two three four</button>
      <button class="quiz-option" type="button" data-correct="false">Five six seven eight</button>
      <button class="quiz-option" type="button" data-correct="false">Nine ten eleven twelve</button>
    </div>
    <div data-question>
      <button class="quiz-option" type="button" data-correct="false">Alpha beta gamma delta</button>
      <button class="quiz-option" type="button" data-correct="true">Echo foxtrot golf hotel</button>
      <button class="quiz-option" type="button" data-correct="false">India juliet kilo lima</button>
    </div>
  </section>
  <script src="../assets/quiz.js"></script>
</body>
</html>
""",
        encoding="utf-8",
    )
    return course


class ValidateCoursesTests(unittest.TestCase):
    def test_valid_course_passes_in_temp_and_explicit_dist_modes(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            _seed_valid_repo(root)

            # Standalone temp-dir build mode (must not create root/dist)
            report = mod.validate_repo(root)
            self.assertTrue(report.ok, msg=f"Unexpected errors: {report.errors}")
            self.assertFalse((root / "dist").exists())
            self.assertGreater(report.html_files_checked, 0)
            self.assertGreater(report.local_links_checked, 0)
            self.assertEqual(report.quizzes_checked, 1)
            self.assertEqual(report.questions_checked, 2)
            self.assertEqual(report.selects_checked, 1)

            # Explicit pre-built dist mode via CLI main
            dist = Path(tmp) / "dist"
            BUILD_MOD.build_site(root, dist)
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            with redirect_stdout(out_buf), redirect_stderr(err_buf):
                code = mod.main(["--root", str(root), "--dist", str(dist)])
            self.assertEqual(code, 0, msg=err_buf.getvalue())
            self.assertIn("[PASS]", out_buf.getvalue())

            # Non-existent explicit --dist fails closed with exit code 1
            missing_dist = Path(tmp) / "no-such-dist"
            err_buf = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_buf):
                code = mod.main(["--root", str(root), "--dist", str(missing_dist)])
            self.assertEqual(code, 1)
            self.assertIn("[FAIL]", err_buf.getvalue())

            # Empty explicit --dist fails closed
            empty_dist = Path(tmp) / "empty-dist"
            empty_dist.mkdir()
            self.assertFalse(mod.validate_repo(root, dist=empty_dist).ok)

            # Missing courses/ directory fails closed
            empty_root = Path(tmp) / "empty-repo"
            empty_root.mkdir()
            self.assertFalse(mod.validate_repo(empty_root).ok)

            # Empty courses/ directory fails closed
            (empty_root / "courses").mkdir()
            self.assertFalse(mod.validate_repo(empty_root).ok)

            # Negative thresholds fail closed
            with self.assertRaises(ValueError):
                mod.validate_repo(root, max_word_spread=-1)
            with self.assertRaises(ValueError):
                mod.validate_repo(root, max_char_spread=-1)
            err_buf = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_buf):
                code = mod.main(["--root", str(root), "--max-word-spread", "-1"])
            self.assertEqual(code, 1)

    def test_broken_relative_href_src_and_md_rewrite_fail(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            lesson.write_text(
                lesson.read_text(encoding="utf-8").replace(
                    "</body>",
                    '<a href="../missing.html">Missing</a>'
                    '<a href="../DOES-NOT-EXIST.md">Missing MD</a>'
                    '<img src="../assets/nope.png" alt="nope">'
                    '<a href="">Empty href</a>'
                    '<script src=""></script>'
                    '<a href="#">Bare hash</a>'
                    '<a href="javascript:alert(1)">Unsafe JS</a>'
                    "</body>",
                ),
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            joined = "\n".join(report.errors)
            self.assertIn("../missing.html", joined)
            self.assertIn("../DOES-NOT-EXIST.html", joined)
            self.assertIn("../assets/nope.png", joined)
            self.assertIn("empty", joined.lower())
            self.assertIn('href="#"', joined)
            self.assertIn("javascript:", joined.lower())

    def test_broken_same_page_and_cross_page_anchors_fail(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            lesson.write_text(
                lesson.read_text(encoding="utf-8").replace(
                    "</body>",
                    '<a href="#no-such-id">Bad self anchor</a>'
                    '<a href="../reference/0001-sheet.html#missing-anchor">Bad cross anchor</a>'
                    '<a href="../reference/0001-sheet.html#named-ok">Valid named anchor</a>'
                    "</body>",
                ),
                encoding="utf-8",
            )
            ref = course / "reference" / "0001-sheet.html"
            ref.write_text(
                ref.read_text(encoding="utf-8").replace("</body>", '<a name="named-ok"></a></body>'),
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            joined = "\n".join(report.errors)
            self.assertIn("#no-such-id", joined)
            self.assertIn("#missing-anchor", joined)
            self.assertNotIn("#named-ok", joined)

    def test_path_traversal_outside_dist_fails_closed(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "secret.txt"
            outside.write_text("do not expose", encoding="utf-8")
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            lesson.write_text(
                lesson.read_text(encoding="utf-8").replace(
                    "</body>",
                    '<a href="../../../../../secret.txt">Escape</a></body>',
                ),
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            self.assertTrue(any("escapes" in err.lower() for err in report.errors), msg=report.errors)

    def test_quiz_dual_parity_passes_word_or_char_balanced_and_fails_visual_skew(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"

            # Word-balanced (0-word spread) but wide char spread (14 chars) -> PASS
            word_bal = """
            <section id="quiz" data-quiz>
              <div data-question>
                <button class="quiz-option" data-correct="true">API key ok</button>
                <button class="quiz-option" data-correct="false">Unauthenticated endpoint</button>
              </div>
            </section>
            """
            # Char-balanced (2-char spread) but 6-word spread -> PASS
            char_bal = """
            <section data-quiz>
              <div data-question>
                <button class="quiz-option" data-correct="false">IdP MFA enforces a strict ok on app</button>
                <button class="quiz-option" data-correct="true">Unauthenticated-endpoints-break-all</button>
              </div>
            </section>
            """
            lesson.write_text(f"<html><body>{word_bal}{char_bal}</body></html>", encoding="utf-8")
            self.assertTrue(mod.validate_repo(root).ok, msg=mod.validate_repo(root).errors)

            # Both word_spread > 4 AND char_spread > 8 -> FAIL
            skewed = """
            <section id="quiz" data-quiz>
              <div data-question>
                <button class="quiz-option" data-correct="true">Short wrong</button>
                <button class="quiz-option" data-correct="false">This is a noticeably much longer option designed to fail both spreads</button>
              </div>
            </section>
            """
            lesson.write_text(f"<html><body>{skewed}</body></html>", encoding="utf-8")
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            joined = "\n".join(report.errors)
            self.assertIn("word_spread=", joined)
            self.assertIn("char_spread=", joined)

    def test_quiz_threshold_bounds_at_zero_and_custom_limits(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            # 1-word spread, 3-char spread
            lesson.write_text(
                """<html><body><section id="quiz" data-quiz>
                  <div data-question>
                    <button class="quiz-option" data-correct="true">One two</button>
                    <button class="quiz-option" data-correct="false">One two ah</button>
                  </div>
                </section></body></html>""",
                encoding="utf-8",
            )
            self.assertFalse(mod.validate_repo(root, max_word_spread=0, max_char_spread=0).ok)
            self.assertTrue(mod.validate_repo(root, max_word_spread=1, max_char_spread=0).ok)
            self.assertTrue(mod.validate_repo(root, max_word_spread=0, max_char_spread=3).ok)

    def test_quiz_structural_errors_caught(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            lesson.write_text(
                """<html><body>
                <section id="quiz" data-quiz></section>
                <section data-quiz>
                  <div data-question>
                    <button class="quiz-option" data-correct="true">Only one</button>
                  </div>
                  <div data-question>
                    <button class="quiz-option" data-correct="false">Zero right A</button>
                    <button class="quiz-option" data-correct="false">Zero right B</button>
                  </div>
                  <div data-question>
                    <button class="quiz-option" data-correct="true">Two right AA</button>
                    <button class="quiz-option" data-correct="true">Two right BB</button>
                  </div>
                  <div data-question>
                    <button class="quiz-option" data-correct="true">   </button>
                    <button class="quiz-option" data-correct="false">Non empty</button>
                  </div>
                </section>
                </body></html>""",
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            joined = "\n".join(report.errors).lower()
            self.assertIn("no [data-question]", joined)
            self.assertIn("at least 2", joined)
            self.assertIn("found 0", joined)
            self.assertIn("found 2", joined)
            self.assertIn("empty", joined)

    def test_quiz_monotone_or_clustered_correct_positions_fail(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"

            def _make_q(correct_idx: int, count: int = 3) -> str:
                opts = []
                for i in range(count):
                    flag = "true" if i == correct_idx else "false"
                    opts.append(f'<button class="quiz-option" data-correct="{flag}">Option {i} text</button>')
                return f'<div data-question>{"".join(opts)}</div>'

            # 2 questions, same index -> FAIL
            lesson.write_text(
                f'<html><body><section id="quiz" data-quiz>{_make_q(0)}{_make_q(0)}</section></body></html>',
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            self.assertTrue(any("same correct" in e.lower() for e in report.errors), msg=report.errors)

            # 4 questions with 3+ options, only 2 unique indices -> FAIL
            qs_low_var = "".join(_make_q(i) for i in (0, 1, 0, 1))
            lesson.write_text(
                f'<html><body><section id="quiz" data-quiz>{qs_low_var}</section></body></html>',
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            self.assertTrue(any("unique" in e.lower() for e in report.errors), msg=report.errors)

            # 5 questions with 3+ options, 3 unique but 3-in-a-row -> FAIL
            qs_cluster = "".join(_make_q(i) for i in (0, 0, 0, 1, 2))
            lesson.write_text(
                f'<html><body><section id="quiz" data-quiz>{qs_cluster}</section></body></html>',
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            self.assertTrue(any("consecutive" in e.lower() for e in report.errors), msg=report.errors)

            # 4 questions with 4 unique indices -> PASS
            qs_ok = "".join(_make_q(i, count=4) for i in (2, 0, 3, 1))
            lesson.write_text(
                f'<html><body><section id="quiz" data-quiz>{qs_ok}</section></body></html>',
                encoding="utf-8",
            )
            self.assertTrue(mod.validate_repo(root).ok, msg=mod.validate_repo(root).errors)

    def test_select_non_empty_defaults_and_missing_value_attr_fail(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            lesson.write_text(
                """<html><body>
                <section id="quiz" data-quiz>
                  <div data-question>
                    <button class="quiz-option" data-correct="true">Alpha beta</button>
                    <button class="quiz-option" data-correct="false">Gamma delta</button>
                  </div>
                </section>
                <select id="s1">
                  <option value="">-- Choose --</option>
                  <option value="a" selected>Alpha</option>
                </select>
                <select id="s2">
                  <option>-- Choose --</option>
                  <option value="a">Alpha</option>
                </select>
                <select id="s3">
                  <option value="" disabled>Placeholder</option>
                  <option value="a">Alpha</option>
                </select>
                <select id="s4">
                  <option value="a" disabled>Only disabled</option>
                </select>
                <select id="s5">
                  <option value="">-- Valid --</option>
                  <option value="a">Alpha</option>
                </select>
                </body></html>""",
                encoding="utf-8",
            )
            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            self.assertEqual(report.selects_checked, 5)
            # s1, s2, s3, s4 fail; s5 passes (exactly 4 select errors)
            select_errors = [e for e in report.errors if "<select>" in e]
            self.assertEqual(len(select_errors), 4, msg=report.errors)
            joined = "\n".join(select_errors)
            self.assertIn("'a'", joined)
            self.assertIn("'-- Choose --'", joined)
            self.assertIn("no non-disabled", joined.lower())

    def test_duplicate_plans_and_readme_index_drift_fail(self) -> None:
        mod = _load_validator()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            course = _seed_valid_repo(root)
            lesson = course / "lessons" / "0001-intro.html"
            lesson.write_text(
                lesson.read_text(encoding="utf-8").replace(
                    "</body>",
                    '<a href="/courses/demo-course/index.html">Root-relative</a></body>',
                ),
                encoding="utf-8",
            )
            plans = root / "plans"
            archive = plans / "archive"
            archive.mkdir(parents=True)
            (plans / "README.md").write_text(
                "# Plans\n\n"
                "- [dup.md](dup.md)\n"
                "- [stale.md](stale.md)\n"
                "```\n- [ignored-in-fence.md](missing-fence.md)\n```\n"
                "Inline `[ignored](missing-inline.md)` code.\n",
                encoding="utf-8",
            )
            (archive / "README.md").write_text("# Archived\n\n", encoding="utf-8")
            (plans / "dup.md").write_text("# Active dup\n", encoding="utf-8")
            (plans / "unindexed-active.md").write_text("# Unindexed active\n", encoding="utf-8")
            (archive / "dup.md").write_text("# Archived dup\n\nSee [bad](../AGENTS.md).\n", encoding="utf-8")

            report = mod.validate_repo(root)
            self.assertFalse(report.ok)
            joined = "\n".join(report.errors)
            self.assertIn("/courses/demo-course/index.html", joined)
            self.assertIn("duplicate", joined.lower())
            self.assertIn("dup.md", joined)
            self.assertIn("stale.md", joined)
            self.assertIn("unindexed-active.md", joined)
            self.assertIn("not indexed in plans/archive/README.md", joined)
            self.assertIn("../AGENTS.md", joined)
            self.assertNotIn("missing-fence.md", joined)
            self.assertNotIn("missing-inline.md", joined)

            # Missing plans/README.md and plans/archive/README.md fail closed
            (plans / "README.md").unlink()
            (archive / "README.md").unlink()
            missing_idx = mod.validate_repo(root)
            self.assertFalse(missing_idx.ok)
            joined_missing = "\n".join(missing_idx.errors)
            self.assertIn("plans/README.md", joined_missing)
            self.assertIn("plans/archive/README.md", joined_missing)

    def test_live_repository_passes_all_invariants(self) -> None:
        mod = _load_validator()
        report = mod.validate_repo(REPO_ROOT)
        self.assertTrue(report.ok, msg="\n".join(report.errors))
        self.assertGreaterEqual(report.html_files_checked, 39)
        self.assertGreaterEqual(report.local_links_checked, 700)
        self.assertGreaterEqual(report.quizzes_checked, 16)
        self.assertGreaterEqual(report.questions_checked, 63)
        self.assertGreaterEqual(report.selects_checked, 180)
        self.assertGreaterEqual(report.archived_plans_checked, 3)


if __name__ == "__main__":
    unittest.main()

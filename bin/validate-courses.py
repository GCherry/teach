#!/usr/bin/env python3
"""Validate Teach Course integrity, quiz parity, <select> defaults, and plans/ hygiene."""

import argparse
import importlib.util
import os
import re
import sys
import tempfile
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from types import ModuleType
from urllib.parse import unquote

EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")

VOID_ELEMENTS = frozenset(
    {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "param",
        "source",
        "track",
        "wbr",
    }
)


@dataclass(frozen=True)
class ValidationReport:
    """Summary of a full repository validation pass."""

    errors: tuple[str, ...]
    html_files_checked: int
    local_links_checked: int
    quizzes_checked: int
    questions_checked: int
    selects_checked: int
    active_plans_checked: int
    archived_plans_checked: int

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0


@dataclass
class _QuizOption:
    line: int
    depth: int
    correct: bool
    chunks: list[str] = field(default_factory=list)


@dataclass
class _QuizQuestion:
    line: int
    depth: int
    options: list[_QuizOption] = field(default_factory=list)


@dataclass
class _Quiz:
    line: int
    depth: int
    questions: list[_QuizQuestion] = field(default_factory=list)


@dataclass
class _SelectOption:
    has_value: bool
    value: str
    selected: bool
    disabled: bool
    chunks: list[str] = field(default_factory=list)


@dataclass
class _SelectControl:
    line: int
    depth: int
    options: list[_SelectOption] = field(default_factory=list)


class _HTMLDocumentInspector(HTMLParser):
    """Single-pass HTML parser tracking ids, local links, quizzes, and <select> controls."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[tuple[str, str, int]] = []
        self.quizzes: list[_Quiz] = []
        self.selects: list[_SelectControl] = []
        self._stack: list[str] = []
        self._in_quiz: _Quiz | None = None
        self._in_question: _QuizQuestion | None = None
        self._in_option: _QuizOption | None = None
        self._in_select: _SelectControl | None = None
        self._in_select_option: _SelectOption | None = None

    def _record_common_attrs(self, tag: str, ad: dict[str, str | None], line: int) -> None:
        elem_id = ad.get("id")
        if elem_id:
            self.ids.add(elem_id)
        if tag == "a":
            anchor_name = ad.get("name")
            if anchor_name:
                self.ids.add(anchor_name)
        for attr in ("href", "src"):
            if attr in ad:
                self.links.append((attr, ad[attr] or "", line))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        ad = dict(attrs)
        line = self.getpos()[0]
        depth = len(self._stack)
        self._record_common_attrs(tag, ad, line)

        classes = set((ad.get("class") or "").split())
        if "data-quiz" in ad:
            quiz = _Quiz(line=line, depth=depth)
            self.quizzes.append(quiz)
            self._in_quiz = quiz
        elif "data-question" in ad and self._in_quiz is not None:
            question = _QuizQuestion(line=line, depth=depth)
            self._in_quiz.questions.append(question)
            self._in_question = question
        elif "quiz-option" in classes and self._in_question is not None:
            option = _QuizOption(line=line, depth=depth, correct=ad.get("data-correct") == "true")
            self._in_question.options.append(option)
            self._in_option = option

        if tag == "select":
            select_el = _SelectControl(line=line, depth=depth)
            self.selects.append(select_el)
            self._in_select = select_el
            self._in_select_option = None
        elif tag == "option" and self._in_select is not None:
            sel_opt = _SelectOption(
                has_value="value" in ad,
                value=ad.get("value") or "",
                selected="selected" in ad,
                disabled="disabled" in ad,
            )
            self._in_select.options.append(sel_opt)
            self._in_select_option = sel_opt

        if tag not in VOID_ELEMENTS:
            self._stack.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._record_common_attrs(tag, dict(attrs), self.getpos()[0])

    def handle_endtag(self, tag: str) -> None:
        while self._stack:
            top = self._stack.pop()
            if top == tag:
                break
        depth = len(self._stack)
        if self._in_option is not None and depth <= self._in_option.depth:
            self._in_option = None
        if self._in_question is not None and depth <= self._in_question.depth:
            self._in_question = None
        if self._in_quiz is not None and depth <= self._in_quiz.depth:
            self._in_quiz = None
        if tag == "option":
            self._in_select_option = None
        if self._in_select is not None and depth <= self._in_select.depth:
            self._in_select = None
            self._in_select_option = None

    def handle_data(self, data: str) -> None:
        if self._in_option is not None:
            self._in_option.chunks.append(data)
        if self._in_select_option is not None:
            self._in_select_option.chunks.append(data)


def _confine_path(base_root: Path, current_dir: Path, raw_rel: str) -> Path | None:
    """Apply a lexical confinement check before resolving or stating a target path."""
    lexical = Path(os.path.normpath(os.path.join(str(current_dir), raw_rel)))
    if not lexical.is_relative_to(base_root):
        return None
    resolved = lexical.resolve()
    if not resolved.is_relative_to(base_root):
        return None
    return resolved


def _validate_dist_links(
    dist_resolved: Path,
    dist_html_files: list[Path],
) -> tuple[int, list[str]]:
    parsed_docs: dict[Path, _HTMLDocumentInspector] = {}
    for html_file in dist_html_files:
        inspector = _HTMLDocumentInspector()
        inspector.feed(html_file.read_text(encoding="utf-8"))
        parsed_docs[html_file.resolve()] = inspector

    local_links_checked = 0
    errors: list[str] = []
    for html_path, inspector in parsed_docs.items():
        rel_doc = html_path.relative_to(dist_resolved).as_posix()
        for attr, raw_val, line in inspector.links:
            val = raw_val.strip()
            lower_val = val.lower()
            if lower_val.startswith(EXTERNAL_SCHEMES):
                continue
            local_links_checked += 1
            if not val:
                errors.append(f'{rel_doc}:{line}: empty {attr}="" attribute')
                continue
            if lower_val.startswith("javascript:"):
                errors.append(f'{rel_doc}:{line}: disallowed javascript: URL in {attr}="{val}"')
                continue
            if val == "#":
                errors.append(f'{rel_doc}:{line}: bare placeholder {attr}="#" link')
                continue
            if val.startswith("#"):
                frag = unquote(val[1:])
                if frag not in inspector.ids:
                    errors.append(f"{rel_doc}:{line}: missing same-document anchor #{frag}")
                continue
            if val.startswith("/") and not val.startswith("//"):
                errors.append(
                    f'{rel_doc}:{line}: root-relative {attr}="{val}" breaks under /teach/ Pages subpath'
                )
                continue
            path_part, _, frag = val.partition("#")
            path_part = path_part.split("?", 1)[0]
            target = _confine_path(dist_resolved, html_path.parent, unquote(path_part))
            if target is None:
                errors.append(f'{rel_doc}:{line}: local {attr}="{val}" escapes dist root')
                continue
            if not target.is_file():
                errors.append(f'{rel_doc}:{line}: broken local {attr}="{val}"')
                continue
            if frag and target in parsed_docs:
                decoded_frag = unquote(frag)
                if decoded_frag not in parsed_docs[target].ids:
                    errors.append(
                        f'{rel_doc}:{line}: missing target anchor #{decoded_frag} in {attr}="{val}"'
                    )
    return local_links_checked, errors


def _validate_course_quizzes(
    rel_doc: str,
    quizzes: list[_Quiz],
    *,
    max_word_spread: int,
    max_char_spread: int,
) -> tuple[int, int, list[str]]:
    errors: list[str] = []
    questions_checked = 0
    for quiz in quizzes:
        if not quiz.questions:
            errors.append(f"{rel_doc}:{quiz.line}: [data-quiz] contains no [data-question] elements")
            continue
        correct_positions: list[int] = []
        min_options: int | None = None
        for q_idx, question in enumerate(quiz.questions, start=1):
            questions_checked += 1
            if len(question.options) < 2:
                errors.append(
                    f"{rel_doc}:{question.line}: quiz Q{q_idx} must have at least 2 .quiz-option "
                    f"elements (found {len(question.options)})"
                )
                continue
            correct_indices = [idx for idx, opt in enumerate(question.options) if opt.correct]
            if len(correct_indices) != 1:
                errors.append(
                    f"{rel_doc}:{question.line}: quiz Q{q_idx} must have exactly 1 "
                    f'data-correct="true" option (found {len(correct_indices)})'
                )
            else:
                correct_positions.append(correct_indices[0])
                option_count = len(question.options)
                min_options = option_count if min_options is None else min(min_options, option_count)
            texts: list[str] = []
            has_empty = False
            for o_idx, opt in enumerate(question.options, start=1):
                normalized = " ".join("".join(opt.chunks).split())
                if not normalized:
                    errors.append(
                        f"{rel_doc}:{opt.line}: quiz Q{q_idx} option {o_idx} text is empty"
                    )
                    has_empty = True
                texts.append(normalized)
            if has_empty:
                continue
            word_counts = [len(t.split()) for t in texts]
            char_counts = [len(t) for t in texts]
            word_spread = max(word_counts) - min(word_counts)
            char_spread = max(char_counts) - min(char_counts)
            if word_spread > max_word_spread and char_spread > max_char_spread:
                errors.append(
                    f"{rel_doc}:{question.line}: quiz Q{q_idx} option lengths skewed "
                    f"(word_spread={word_spread} > {max_word_spread}, counts={word_counts}; "
                    f"char_spread={char_spread} > {max_char_spread}, counts={char_counts})"
                )
        if len(correct_positions) >= 2:
            unique_positions = len(set(correct_positions))
            if unique_positions < 2:
                errors.append(
                    f"{rel_doc}:{quiz.line}: all quiz questions share the same correct option "
                    f"index ({correct_positions})"
                )
            elif len(correct_positions) >= 4 and min_options is not None and min_options >= 3:
                if unique_positions < 3:
                    errors.append(
                        f"{rel_doc}:{quiz.line}: quiz needs at least 3 unique correct option "
                        f"indices across {len(correct_positions)} questions (got {correct_positions})"
                    )
                for idx in range(len(correct_positions) - 2):
                    if correct_positions[idx] == correct_positions[idx + 1] == correct_positions[idx + 2]:
                        errors.append(
                            f"{rel_doc}:{quiz.line}: quiz has 3 consecutive questions with the same "
                            f"correct option index ({correct_positions})"
                        )
                        break
    return len(quizzes), questions_checked, errors


def _validate_course_selects(
    rel_doc: str,
    selects: list[_SelectControl],
) -> tuple[int, list[str]]:
    errors: list[str] = []
    for select_el in selects:
        non_disabled = [opt for opt in select_el.options if not opt.disabled]
        if not non_disabled:
            errors.append(f"{rel_doc}:{select_el.line}: <select> has no non-disabled <option> elements")
            continue
        selected_opts = [opt for opt in non_disabled if opt.selected]
        default_opt = selected_opts[-1] if selected_opts else non_disabled[0]
        if default_opt.has_value:
            effective_val = default_opt.value
        else:
            effective_val = " ".join("".join(default_opt.chunks).split())
        if effective_val != "":
            errors.append(
                f"{rel_doc}:{select_el.line}: <select> default <option> value is "
                f"{effective_val!r} (expected '')"
            )
    return len(selects), errors


def _iter_markdown_links(md_path: Path) -> list[tuple[int, str]]:
    """Extract relative Markdown link targets outside fenced code blocks and inline code."""
    links: list[tuple[int, str]] = []
    in_fence = False
    for line_no, raw_line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), start=1):
        if raw_line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        cleaned = INLINE_CODE_RE.sub("", raw_line)
        for match in MD_LINK_RE.finditer(cleaned):
            links.append((line_no, match.group(1).strip()))
    return links


def _validate_plans_hygiene(root_resolved: Path) -> tuple[int, int, list[str]]:
    plans_dir = root_resolved / "plans"
    if not plans_dir.is_dir():
        return 0, 0, []

    archive_dir = plans_dir / "archive"
    active_plans = {p.name: p for p in sorted(plans_dir.glob("*.md")) if p.name != "README.md"}
    archived_plans = (
        {p.name: p for p in sorted(archive_dir.glob("*.md")) if p.name != "README.md"}
        if archive_dir.is_dir()
        else {}
    )
    errors: list[str] = []

    for dup_name in sorted(active_plans.keys() & archived_plans.keys()):
        errors.append(
            f"plans/{dup_name}: duplicate plan present in both plans/{dup_name} "
            f"and plans/archive/{dup_name}"
        )

    plans_readme = plans_dir / "README.md"
    archive_readme = archive_dir / "README.md"
    if not plans_readme.is_file():
        errors.append("plans/README.md: missing active plan index file")
    if archive_dir.is_dir() and not archive_readme.is_file():
        errors.append("plans/archive/README.md: missing archived plan index file")

    indexed_active: set[Path] = set()
    indexed_archived: set[Path] = set()
    for md_path in sorted(plans_dir.rglob("*.md")):
        rel_md = md_path.relative_to(root_resolved).as_posix()
        resolved_md = md_path.resolve()
        for line_no, raw_target in _iter_markdown_links(md_path):
            lower_target = raw_target.lower()
            if not raw_target or lower_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if raw_target.startswith("/") and not raw_target.startswith("//"):
                errors.append(
                    f"{rel_md}:{line_no}: root-relative Markdown link ({raw_target}) is not portable"
                )
                continue
            path_part = raw_target.split("#", 1)[0].split("?", 1)[0]
            target = _confine_path(root_resolved, md_path.parent, unquote(path_part))
            if target is None:
                errors.append(
                    f"{rel_md}:{line_no}: relative Markdown link ({raw_target}) escapes repo root"
                )
                continue
            if not target.exists():
                errors.append(
                    f"{rel_md}:{line_no}: broken relative Markdown link ({raw_target})"
                )
                continue
            if resolved_md == plans_readme.resolve():
                indexed_active.add(target)
            elif archive_dir.is_dir() and resolved_md == archive_readme.resolve():
                indexed_archived.add(target)

    if plans_readme.is_file():
        for plan_path in active_plans.values():
            if plan_path.resolve() not in indexed_active:
                rel_plan = plan_path.relative_to(root_resolved).as_posix()
                errors.append(f"{rel_plan}: plan file is not indexed in plans/README.md")

    if archive_readme.is_file():
        for plan_path in archived_plans.values():
            if plan_path.resolve() not in indexed_archived:
                rel_plan = plan_path.relative_to(root_resolved).as_posix()
                errors.append(f"{rel_plan}: plan file is not indexed in plans/archive/README.md")

    return len(active_plans), len(archived_plans), errors


def _load_build_module() -> ModuleType:
    build_path = Path(__file__).resolve().parent / "build-teach-site.py"
    spec = importlib.util.spec_from_file_location("teach_build_site", build_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load build script: {build_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run_with_dist(
    root_resolved: Path,
    dist_resolved: Path,
    *,
    max_word_spread: int,
    max_char_spread: int,
) -> ValidationReport:
    if not dist_resolved.is_dir():
        return ValidationReport(
            errors=(f"{dist_resolved}: dist directory does not exist",),
            html_files_checked=0,
            local_links_checked=0,
            quizzes_checked=0,
            questions_checked=0,
            selects_checked=0,
            active_plans_checked=0,
            archived_plans_checked=0,
        )

    dist_html_files = sorted(dist_resolved.rglob("*.html"))
    if not dist_html_files:
        return ValidationReport(
            errors=(f"{dist_resolved}: dist directory contains no .html files",),
            html_files_checked=0,
            local_links_checked=0,
            quizzes_checked=0,
            questions_checked=0,
            selects_checked=0,
            active_plans_checked=0,
            archived_plans_checked=0,
        )

    local_links_checked, errors = _validate_dist_links(dist_resolved, dist_html_files)

    quizzes_checked = 0
    questions_checked = 0
    selects_checked = 0
    for html_file in sorted((root_resolved / "courses").rglob("*.html")):
        rel_doc = html_file.relative_to(root_resolved).as_posix()
        inspector = _HTMLDocumentInspector()
        inspector.feed(html_file.read_text(encoding="utf-8"))
        q_count, qn_count, q_errors = _validate_course_quizzes(
            rel_doc,
            inspector.quizzes,
            max_word_spread=max_word_spread,
            max_char_spread=max_char_spread,
        )
        s_count, s_errors = _validate_course_selects(rel_doc, inspector.selects)
        quizzes_checked += q_count
        questions_checked += qn_count
        selects_checked += s_count
        errors.extend(q_errors)
        errors.extend(s_errors)

    active_plans_checked, archived_plans_checked, plan_errors = _validate_plans_hygiene(root_resolved)
    errors.extend(plan_errors)

    return ValidationReport(
        errors=tuple(errors),
        html_files_checked=len(dist_html_files),
        local_links_checked=local_links_checked,
        quizzes_checked=quizzes_checked,
        questions_checked=questions_checked,
        selects_checked=selects_checked,
        active_plans_checked=active_plans_checked,
        archived_plans_checked=archived_plans_checked,
    )


def validate_repo(
    root: Path,
    *,
    dist: Path | None = None,
    max_word_spread: int = 4,
    max_char_spread: int = 8,
) -> ValidationReport:
    """Validate Courses, generated HTML links, quizzes, <select> defaults, and plans/."""
    if max_word_spread < 0:
        raise ValueError(f"max_word_spread must be >= 0 (got {max_word_spread})")
    if max_char_spread < 0:
        raise ValueError(f"max_char_spread must be >= 0 (got {max_char_spread})")

    root_resolved = root.resolve()
    courses_dir = root_resolved / "courses"
    if not courses_dir.is_dir():
        return ValidationReport(
            errors=(f"Missing courses directory: {courses_dir}",),
            html_files_checked=0,
            local_links_checked=0,
            quizzes_checked=0,
            questions_checked=0,
            selects_checked=0,
            active_plans_checked=0,
            archived_plans_checked=0,
        )

    course_dirs = [p for p in courses_dir.iterdir() if p.is_dir()]
    if not course_dirs:
        return ValidationReport(
            errors=(f"No Course directories found under {courses_dir}",),
            html_files_checked=0,
            local_links_checked=0,
            quizzes_checked=0,
            questions_checked=0,
            selects_checked=0,
            active_plans_checked=0,
            archived_plans_checked=0,
        )

    if dist is not None:
        return _run_with_dist(
            root_resolved,
            dist.resolve(),
            max_word_spread=max_word_spread,
            max_char_spread=max_char_spread,
        )

    build_mod = _load_build_module()
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_dist = Path(tmp_dir) / "dist"
        build_mod.build_site(root_resolved, tmp_dist)
        return _run_with_dist(
            root_resolved,
            tmp_dist.resolve(),
            max_word_spread=max_word_spread,
            max_char_spread=max_char_spread,
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate Teach Course links, quiz parity, <select> defaults, and plans/ hygiene."
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--dist", type=Path, default=None)
    parser.add_argument("--max-word-spread", type=int, default=4)
    parser.add_argument("--max-char-spread", type=int, default=8)
    args = parser.parse_args(argv)

    try:
        report = validate_repo(
            args.root,
            dist=args.dist,
            max_word_spread=args.max_word_spread,
            max_char_spread=args.max_char_spread,
        )
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    if not report.ok:
        for err in report.errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        print(
            f"[FAIL] {len(report.errors)} validation error(s) found.",
            file=sys.stderr,
        )
        return 1

    print(
        "[PASS] "
        f"{report.html_files_checked} HTML file(s), "
        f"{report.local_links_checked} local link(s), "
        f"{report.quizzes_checked} quiz(zes) / {report.questions_checked} question(s), "
        f"{report.selects_checked} select(s), "
        f"{report.active_plans_checked} active / {report.archived_plans_checked} archived plan(s) validated."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

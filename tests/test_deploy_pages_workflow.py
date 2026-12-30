"""Stdlib-only regression tests for GitHub Actions Node 24 majors and Dependabot."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS_DIR = REPO_ROOT / ".github" / "workflows"
DEPENDABOT_PATH = REPO_ROOT / ".github" / "dependabot.yml"

MIN_NODE24_ACTION_MAJORS = {
    "actions/checkout": 5,
    "actions/setup-python": 6,
    "actions/configure-pages": 6,
    "actions/upload-pages-artifact": 5,
    "actions/deploy-pages": 5,
}

USES_RE = re.compile(
    r'^\s*(?:-\s*)?uses:\s*["\']?([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)@([^\s"\'#]+)["\']?(?:\s*#\s*(.*))?$'
)
MAJOR_TAG_RE = re.compile(r"^v(\d+)(?:\.\d+)*$")
SHA_REF_RE = re.compile(r"^[0-9a-f]{40}$", re.IGNORECASE)
COMMENT_MAJOR_RE = re.compile(r"\bv(\d+)(?:\.\d+)*\b")


def _extract_action_uses(workflow_path: Path) -> list[tuple[int, str, str, int | None]]:
    """Return (line_no, action_slug, raw_ref, major_version) for uncommented uses: lines."""
    entries: list[tuple[int, str, str, int | None]] = []
    for line_no, raw_line in enumerate(workflow_path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = USES_RE.match(raw_line)
        if not match:
            continue
        action, ref, comment = match.group(1), match.group(2), match.group(3) or ""
        tag_match = MAJOR_TAG_RE.match(ref)
        if tag_match:
            major: int | None = int(tag_match.group(1))
        elif SHA_REF_RE.match(ref):
            c_match = COMMENT_MAJOR_RE.search(comment)
            major = int(c_match.group(1)) if c_match else None
        else:
            major = None
        entries.append((line_no, action, ref, major))
    return entries


class DeployPagesWorkflowTests(unittest.TestCase):
    def test_workflows_pin_node24_compatible_action_majors(self) -> None:
        workflow_files = sorted(
            p for p in WORKFLOWS_DIR.iterdir() if p.suffix in {".yml", ".yaml"} and p.is_file()
        )
        self.assertTrue(workflow_files, f"No workflow files found in {WORKFLOWS_DIR}")

        seen_in_deploy_pages: set[str] = set()
        failures: list[str] = []

        for wf_path in workflow_files:
            rel = wf_path.relative_to(REPO_ROOT).as_posix()
            for line_no, action, ref, major in _extract_action_uses(wf_path):
                if wf_path.name == "deploy-pages.yml":
                    seen_in_deploy_pages.add(action)
                if action not in MIN_NODE24_ACTION_MAJORS:
                    continue
                min_major = MIN_NODE24_ACTION_MAJORS[action]
                if major is None:
                    failures.append(
                        f"{rel}:{line_no}: {action}@{ref} has no parseable v<major> version (need >= v{min_major})"
                    )
                elif major < min_major:
                    failures.append(
                        f"{rel}:{line_no}: {action}@{ref} targets Node 20 (need >= v{min_major} for Node 24)"
                    )

        missing = sorted(set(MIN_NODE24_ACTION_MAJORS) - seen_in_deploy_pages)
        if missing:
            failures.append(f".github/workflows/deploy-pages.yml: missing expected actions: {missing}")

        self.assertEqual(failures, [], msg="\n".join(failures))

    def test_dependabot_checks_github_actions_monthly(self) -> None:
        self.assertTrue(DEPENDABOT_PATH.is_file(), f"Missing {DEPENDABOT_PATH}")
        lines = [
            line
            for line in DEPENDABOT_PATH.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        content = "\n".join(lines)
        self.assertRegex(content, r"(?m)^version:\s*2\s*$")
        self.assertRegex(content, r'(?m)^\s*-\s*package-ecosystem:\s*["\']?github-actions["\']?\s*$')
        self.assertRegex(content, r'(?m)^\s*directory:\s*["\']?/["\']?\s*$')
        self.assertRegex(content, r'(?m)^\s*interval:\s*["\']?monthly["\']?\s*$')


if __name__ == "__main__":
    unittest.main()

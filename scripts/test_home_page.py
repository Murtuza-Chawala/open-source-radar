"""The home page's fresh beginner issues (scripts/pages/home.py)."""

from __future__ import annotations

import unittest
from pathlib import Path

from pages import common, home


def issue(repo: str, number: int, **extra) -> dict:
    return {
        "repo": repo,
        "number": number,
        "title": f"Issue {number} in {repo}",
        "url": f"https://github.com/{repo}/issues/{number}",
        "level": "beginner",
        "comments": 1,
        "created": "2026-12-20",
        **extra,
    }


class FreshIssuesTests(unittest.TestCase):
    def ctx(self, issues: list[dict]) -> common.Context:
        return common.Context(root=Path("."), generated_at="2026-12-28T05:00:00Z", issues=issues)

    def test_skips_an_issue_someone_asked_to_take_in_the_last_21_days(self):
        picked = home.fresh_issues(
            self.ctx(
                [
                    issue("a/one", 1, latest_claim_at="2026-12-23T10:00:00Z"),
                    issue("b/two", 2, latest_claim_at="2026-11-01T10:00:00Z"),
                    issue("c/three", 3),
                ]
            )
        )
        self.assertEqual([p["repo"] for p in picked], ["b/two", "c/three"])

    def test_data_without_claim_fields_keeps_working(self):
        picked = home.fresh_issues(self.ctx([issue("a/one", 1), issue("b/two", 2, latest_claim_at=None)]))
        self.assertEqual(len(picked), 2)


if __name__ == "__main__":
    unittest.main()

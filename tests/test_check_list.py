import datetime as dt
import io
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_list  # noqa: E402

TEXT = """# List

**1 hand-picked projects**, checked every week.

## Contents

- [Tools](#tools)

## Most Starred

<!-- stars:start -->
<!-- stars:end -->

## Tools

- [one](https://github.com/asha/one) - Does one thing.
- [two](https://github.com/asha/two) - Does two | things.

## Related Lists

- [other](https://github.com/asha/other) - Another list.
"""
CONFIG = {"no_age_limit_sections": ["Datasets"], "no_age_limit": ["asha/model"], "licence_checked_by_hand": ["asha/readme-licence"]}
INFO = {"full_name": "asha/one", "archived": False, "license": {"spdx_id": "MIT"}, "pushed_at": "2026-12-01T00:00:00Z"}
TODAY = dt.date(2027, 1, 1)


def review(repo="asha/one", section="Tools", **changes):
    entry = {"repo": repo, "section": section, "line": 1}
    return check_list.review(entry, {**INFO, "full_name": repo, **changes}, CONFIG, TODAY)


class Format(unittest.TestCase):
    def test_only_projects_are_counted(self):
        found, problems = check_list.entries(TEXT)
        self.assertEqual([e["repo"] for e in found], ["asha/one", "asha/two"])
        self.assertEqual(problems, [])

    def test_mistakes_are_found(self):
        for line in (
            "- [one](https://github.com/Asha/One) - The same project again.",
            "- [three](https://github.com/asha/three) - No period at the end",
            "- [three](https://example.com/three) - Not on GitHub.",
            "- [three](https://github.com/asha/three): Wrong separator.",
            "* https://github.com/asha/three",
        ):
            with self.subTest(line):
                text = TEXT.replace("\n## Related", line + "\n\n## Related")
                self.assertEqual(len(check_list.entries(text)[1]), 1)


class Review(unittest.TestCase):
    def test_good(self):
        self.assertEqual(review(), [])

    def test_bad(self):
        old = "2024-01-01T00:00:00Z"
        for changes in ({"archived": True}, {"license": None}, {"pushed_at": old}, {"full_name": "asha/new-name"}):
            with self.subTest(changes):
                self.assertEqual(len(review(**changes)), 1)
        self.assertEqual(len(check_list.review({"repo": "a/b", "section": "Tools", "line": 1}, None, CONFIG, TODAY)), 1)

    def test_exceptions(self):
        old = "2020-01-01T00:00:00Z"
        self.assertEqual(review(section="Datasets", pushed_at=old), [])
        self.assertEqual(review(repo="asha/model", pushed_at=old), [])
        self.assertEqual(review(repo="asha/readme-licence", license=None), [])


class Update(unittest.TestCase):
    def test_count_and_table(self):
        found, _ = check_list.entries(TEXT)
        table = check_list.star_table([(950, found[0]), (12345, found[1])])
        text = check_list.fill(TEXT, 2, table)
        self.assertIn("**2 hand-picked projects**", text)
        self.assertLess(text.index("| 12.3k |"), text.index("| 950 |"))
        self.assertIn("two \\| things", text)
        self.assertEqual(check_list.fill(text, 2, table), text)
        self.assertEqual(check_list.entries(text)[0][0]["repo"], "asha/one")

    def test_real_list(self):
        found, problems = check_list.entries(check_list.README.read_text(encoding="utf-8"))
        self.assertEqual(problems, [])
        self.assertTrue(found)


class Fetch(unittest.TestCase):
    def fetch(self, *answers):
        with mock.patch.object(check_list.urllib.request, "urlopen", side_effect=answers) as opened, mock.patch.object(check_list.time, "sleep"):
            try:
                return check_list.fetch("asha/one"), opened.call_count
            except urllib.error.HTTPError as error:
                return error.code, opened.call_count

    def error(self, code):
        return urllib.error.HTTPError("https://api.github.com", code, "", {}, None)

    def test_a_short_problem_is_tried_again(self):
        self.assertEqual(self.fetch(self.error(503), urllib.error.URLError("reset"), io.BytesIO(b"{}")), ({}, 3))

    def test_it_stops_at_the_end(self):
        self.assertEqual(self.fetch(*[self.error(503)] * 9), (503, 4))

    def test_other_errors_are_not_tried_again(self):
        self.assertEqual(self.fetch(self.error(404)), (None, 1))
        self.assertEqual(self.fetch(self.error(403)), (403, 1))


if __name__ == "__main__":
    unittest.main()

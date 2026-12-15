"""Tests for profile_release.py. Run: python3 -m unittest discover -s scripts"""

import unittest
from pathlib import Path

import profile_release as pr

README = (Path(__file__).resolve().parents[1] / "profile" / "README.md").read_text(encoding="utf-8")


class UpdateTest(unittest.TestCase):
    def test_rewrites_only_the_block(self):
        new = pr.update(README, "v9.8.7", "2031-01-02")
        self.assertIn("<!-- fission-release:begin v9.8.7 ", new)
        self.assertIn("/releases/tag/v9.8.7)", new)
        self.assertIn("/changelog/v9.8.7/", new)
        self.assertIn("/releases/download/v9.8.7/SHA256SUMS", new)
        self.assertEqual(pr.BLOCK.sub("", new), pr.BLOCK.sub("", README))

    def test_same_release_is_a_no_op(self):
        once = pr.update(README, "v9.8.7", "2031-01-02")
        self.assertEqual(pr.update(once, "v9.8.7", "2031-01-02"), once)

    def test_refuses_older_release_and_bad_input(self):
        newer = pr.update(README, "v9.8.7", "2031-01-02")
        with self.assertRaises(SystemExit):
            pr.update(newer, "v9.8.6", "2031-01-03")
        self.assertIn("begin v9.8.6 ", pr.update(newer, "v9.8.6", "2031-01-03", allow_rollback=True))
        for tag, date in (("v1.3.0-rc.1", "2031-01-02"), ("v1.3.0", "tomorrow")):
            with self.assertRaises(SystemExit):
                pr.update(README, tag, date)
        with self.assertRaises(SystemExit):
            pr.update("no block here\n", "v9.8.7", "2031-01-02")

    def test_links_are_found_once_and_classified(self):
        urls = pr.links(README)
        self.assertEqual(len(urls), len(set(urls)))
        self.assertIn("https://studio.fission-systems.dev", urls)
        self.assertTrue(pr.FIRST_PARTY.match("https://github.com/fission-systems/Fission/releases/tag/v1.2.0"))
        self.assertTrue(pr.FIRST_PARTY.match("https://docs.fission-systems.dev/changelog/v1.2.0/"))
        self.assertFalse(pr.FIRST_PARTY.match("https://discord.gg/grDMvFfDRx"))
        self.assertFalse(pr.FIRST_PARTY.match("https://img.shields.io/github/v/release/fission-systems/Fission"))


if __name__ == "__main__":
    unittest.main()

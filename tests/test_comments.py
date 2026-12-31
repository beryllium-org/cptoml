import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from cptoml import fetch, put


class CommentTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "settings.toml"
        self.path.write_text("[example]\ncount = 0\n")

    def test_integer_round_trip(self):
        put("count", 123, "example", toml=str(self.path), comment="units")
        self.assertEqual(fetch("count", "example", toml=str(self.path)), 123)

    def test_hash_inside_string_and_comment(self):
        for value in ['"#blue"', "'#blue'"]:
            with self.subTest(value=value):
                self.path.write_text("color = " + value + " # note #2\n")
                self.assertEqual(fetch("color", toml=str(self.path)), "#blue")

    def test_escaped_double_quote_does_not_start_comment(self):
        self.path.write_text('text = "a\\"#b" # note\n')
        self.assertEqual(fetch("text", toml=str(self.path)), 'a\\"#b')

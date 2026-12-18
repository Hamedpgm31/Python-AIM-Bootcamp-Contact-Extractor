import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from openpyxl import load_workbook

import app
from file_handler import FileError


class AppTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.output = self.folder / "output"

    def make(self, content):
        path = self.folder / "contacts.txt"
        path.write_bytes(content.encode("utf-8"))
        return path

    def process(self, path):
        with contextlib.redirect_stdout(io.StringIO()):
            return app.process_file(path, self.output)

    def test_excel_and_removal(self):
        path = self.make("Email: a@b.com\r\nTel: 021-12345678\r\nBad: 0912345\r\n")
        excel = self.process(path)
        rows = list(load_workbook(excel).active.values)
        self.assertEqual(rows, [("Type", "Value"), ("Email", "a@b.com"),
                                ("Phone", "021-12345678")])
        self.assertEqual(path.read_bytes(), b"Email: \r\nTel: \r\nBad: 0912345\r\n")

    def test_older_export_is_kept(self):
        first = self.process(self.make("a@b.com"))
        second = self.process(self.make("c@d.com"))
        self.assertNotEqual(first, second)
        self.assertTrue(first.exists())

    def test_empty_and_no_contacts(self):
        for content in ("", "just text, 2015"):
            path = self.make(content)
            self.assertIsNone(self.process(path))
            self.assertEqual(path.read_text(encoding="utf-8"), content)

    def test_missing_file(self):
        with self.assertRaises(FileError):
            self.process(self.folder / "nothing.txt")

    def test_text_unchanged_if_excel_fails(self):
        path = self.make("a@b.com")
        with patch("excel_writer.Workbook.save", side_effect=PermissionError):
            with self.assertRaises(FileError):
                self.process(path)
        self.assertEqual(path.read_text(encoding="utf-8"), "a@b.com")


if __name__ == "__main__":
    unittest.main()

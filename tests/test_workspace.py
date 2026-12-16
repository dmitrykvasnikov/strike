import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from workspace import Workspace


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "workspace"
        self.root.mkdir()
        self.workspace = Workspace(self.root)

    def test_reads_nested_utf8_file(self):
        notes = self.root / "docs" / "notes.txt"
        notes.parent.mkdir()
        notes.write_text("Привет!\n", encoding="utf-8")

        self.assertEqual(self.workspace.read_file("docs/notes.txt"), "Привет!\n")

    def test_accepts_exactly_64_kib(self):
        text = "é" * 32768
        (self.root / "notes.txt").write_text(text, encoding="utf-8")
        self.assertEqual(self.workspace.read_file("notes.txt"), text)

    def test_rejects_one_byte_over_64_kib(self):
        text = "é" * 32768 + "!"
        (self.root / "notes.txt").write_text(text, encoding="utf-8")
        with self.assertRaises(ValueError):
            self.workspace.read_file("notes.txt")

    def test_missing_file_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            self.workspace.read_file("missing.txt")

    def test_rejects_absolute_path_even_inside_workspace(self):
        notes = self.root / "notes.txt"
        notes.write_text("Notes", encoding="utf-8")
        with self.assertRaises(PermissionError):
            self.workspace.read_file(str(notes))

    def test_rejects_parent_escape(self):
        outside = self.root.parent / "private.txt"
        outside.write_text("Private", encoding="utf-8")
        with self.assertRaises(PermissionError):
            self.workspace.read_file("../private.txt")

    def test_rejects_symlink_escape(self):
        outside = self.root.parent / "private.txt"
        outside.write_text("Private", encoding="utf-8")
        (self.root / "link.txt").symlink_to(outside)
        with self.assertRaises(PermissionError):
            self.workspace.read_file("link.txt")

    def test_rejects_env_file_and_its_alias(self):
        secret = self.root / ".env"
        secret.write_text("DUMMY=example", encoding="utf-8")
        (self.root / "alias.txt").symlink_to(secret)
        for path in (".env", "alias.txt"):
            with self.subTest(path=path), self.assertRaises(PermissionError):
                self.workspace.read_file(path)

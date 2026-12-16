import unittest
from unittest.mock import Mock

from tools import ToolError, Tools
from workspace import Workspace


class ToolsTests(unittest.TestCase):
    def setUp(self):
        self.workspace = Mock(spec=Workspace)
        self.tools = Tools(self.workspace)

    def test_read_file_returns_workspace_text_unchanged(self):
        self.workspace.read_file.return_value = "Привет!\n"

        result = self.tools.read_file("docs/notes.txt")

        self.assertEqual(result, "Привет!\n")
        self.workspace.read_file.assert_called_once_with("docs/notes.txt")

    def test_read_file_translates_errors_and_preserves_cause(self):
        cases = [
            (FileNotFoundError("/private/notes.txt"), "File not found"),
            (PermissionError("/private/.env"), "Access denied"),
            (IsADirectoryError("/private/docs"), "Path is a directory"),
            (
                UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte"),
                "File is not valid UTF-8",
            ),
            (ValueError("too large"), "Invalid path or file exceeds size limit"),
            (OSError("disk error"), "Cannot read file"),
        ]
        for cause, message in cases:
            with self.subTest(error=type(cause).__name__):
                self.workspace.read_file.side_effect = cause

                with self.assertRaises(ToolError) as caught:
                    self.tools.read_file("notes.txt")

                self.assertEqual(str(caught.exception), message)
                self.assertIs(caught.exception.__cause__, cause)

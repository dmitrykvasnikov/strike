from workspace import Workspace


class ToolError(Exception):
    pass


class Tools:
    def __init__(self, workspace: Workspace) -> None:
        self._workspace = workspace

    def read_file(self, path: str) -> str:
        try:
            return self._workspace.read_file(path)
        except FileNotFoundError as error:
            raise ToolError("File not found") from error
        except PermissionError as error:
            raise ToolError("Access denied") from error
        except IsADirectoryError as error:
            raise ToolError("Path is a directory") from error
        except UnicodeDecodeError as error:
            raise ToolError("File is not valid UTF-8") from error
        except ValueError as error:
            raise ToolError("Invalid path or file exceeds size limit") from error
        except OSError as error:
            raise ToolError("Cannot read file") from error

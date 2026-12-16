from pathlib import Path

MAX_READ_BYTES = 64 * 1024


class Workspace:
    def __init__(self, root: Path) -> None:
        self._root = root.resolve(strict=True)

        if not self._root.is_dir():
            raise NotADirectoryError(root)

    def _resolve_path(self, path: str) -> Path:
        requested = Path(path)

        if requested.is_absolute():
            raise PermissionError("Absolute paths are forbidden")

        target = (self._root / requested).resolve()

        if not target.is_relative_to(self._root):
            raise PermissionError("Path outside workspace")

        if ".env" in target.relative_to(self._root).parts:
            raise PermissionError("Access to .env is forbidden")

        return target

    def read_file(self, path: str) -> str:
        target = self._resolve_path(path)
        with target.open("rb") as file:
            data = file.read(MAX_READ_BYTES + 1)
        if len(data) > MAX_READ_BYTES:
            raise ValueError("File exceeds the read limit!")
        return data.decode("utf-8")

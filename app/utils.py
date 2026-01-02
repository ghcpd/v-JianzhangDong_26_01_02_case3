def read_file(path: str, encoding: str = "utf-8") -> str:
    """Read a text file and return its contents (safe, with encoding)."""
    try:
        with open(path, "r", encoding=encoding) as f:
            return f.read()
    except Exception as exc:
        raise IOError(f"failed to read {path}: {exc}") from exc


def write_file(path: str, content: str, encoding: str = "utf-8") -> None:
    """Write text to a file using the specified encoding."""
    try:
        with open(path, "w", encoding=encoding) as f:
            f.write(content)
    except Exception as exc:
        raise IOError(f"failed to write {path}: {exc}") from exc

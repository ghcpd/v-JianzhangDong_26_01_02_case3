from __future__ import annotations

from pathlib import Path
from typing import Union


def read_file(path: Union[str, Path], encoding: str = "utf-8") -> str:
    """Read and return the contents of a file (raises on error)."""
    p = Path(path)
    with p.open("r", encoding=encoding) as f:
        return f.read()


def write_file(path: Union[str, Path], content: str, encoding: str = "utf-8") -> None:
    """Write content to a file, creating parents as needed."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding=encoding) as f:
        f.write(content)

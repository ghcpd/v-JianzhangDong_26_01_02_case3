from typing import Optional
import os

def read_file(path: str, encoding: str = 'utf-8') -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    with open(path, 'r', encoding=encoding) as f:
        return f.read()


def write_file(path: str, content: str, encoding: str = 'utf-8') -> None:
    dirpath = os.path.dirname(path)
    if dirpath and not os.path.exists(dirpath):
        os.makedirs(dirpath, exist_ok=True)
    with open(path, 'w', encoding=encoding) as f:
        f.write(content)

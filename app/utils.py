from typing import Optional

def read_file(path: str) -> Optional[str]:
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File {path} not found")
        return None
    except IOError as e:
        print(f"Error reading file {path}: {e}")
        return None

def write_file(path: str, content: str) -> bool:
    try:
        with open(path, "w") as f:
            f.write(content)
        return True
    except IOError as e:
        print(f"Error writing to file {path}: {e}")
        return False

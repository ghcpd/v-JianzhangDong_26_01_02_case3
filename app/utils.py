def read_file(path: str) -> str:
    try:
        with open(path, "r") as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File {path} not found")
    except Exception as e:
        raise Exception(f"Error reading file {path}: {e}")

def write_file(path: str, content: str):
    try:
        with open(path, "w") as f:
            f.write(content)
    except Exception as e:
        raise Exception(f"Error writing to file {path}: {e}")

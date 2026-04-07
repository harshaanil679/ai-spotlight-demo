import os

STORAGE_DIR = os.path.join(os.path.dirname(__file__), "..", "storage")


def read_storage_file(path: str) -> str:
    # TODO: fix this
    # Bug: path is joined as-is — "../" sequences and absolute paths are not rejected
    full_path = os.path.join(STORAGE_DIR, path)
    with open(full_path, "r") as f:
        return f.read()

import os

STORAGE_DIR = os.path.join(os.path.dirname(__file__), "..", "storage")


def read_storage_file(path: str) -> str:
    storage = os.path.realpath(STORAGE_DIR)
    full_path = os.path.realpath(os.path.join(storage, path))
    if not full_path.startswith(storage + os.sep):
        raise PermissionError("Path outside storage directory")
    with open(full_path, "r") as f:
        return f.read()

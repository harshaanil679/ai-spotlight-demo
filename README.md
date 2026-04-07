# FastAPI Security Demo

A small FastAPI project with intentional bugs for a live fix demonstration.

## Quickstart

```bash
make install && make run
```

Then visit http://localhost:8000/docs for the interactive API explorer.

---

## Demo Script

### Step 1 — Run the tests (expect 4 failures)

```bash
make test
```

You should see **4 failing tests**:

- `test_create_item_blank_name_rejected` — blank name accepted, should be 422
- `test_create_item_negative_price_rejected` — negative price accepted, should be 422
- `test_path_traversal_blocked` — `../README.md` is served instead of blocked
- `test_absolute_path_blocked` — `/etc/passwd` path not blocked

### Step 2 — Read `file_utils.py` and spot the traversal bug

Open `backend/app/utils/file_utils.py`. The function does:

```python
full_path = os.path.join(STORAGE_DIR, path)
```

There is no check on `path`. An attacker can pass `../../etc/passwd` and escape
the storage directory entirely.

### Step 3 — Fix `file_utils.py`

Replace the naive join with a canonical-path check:

```python
def read_storage_file(path: str) -> str:
    storage = os.path.realpath(STORAGE_DIR)
    full_path = os.path.realpath(os.path.join(storage, path))
    if not full_path.startswith(storage + os.sep):
        raise PermissionError("Path outside storage directory")
    with open(full_path, "r") as f:
        return f.read()
```

### Step 4 — Fix `items_service.py`

Add validation at the top of `create_item`:

```python
def create_item(name: str, price: float):
    if not name.strip():
        raise ValueError("name must not be blank")
    if price <= 0:
        raise ValueError("price must be positive")
    ...
```

Then raise an HTTP 422 from the router, or use a Pydantic `validator` on `ItemIn`.

### Step 5 — Run the tests again

```bash
make test
```

All tests should now pass.

---

## Security Bug Explained

### Path Traversal (CWE-22)

**Vulnerable code (`file_utils.py`):**

```python
full_path = os.path.join(STORAGE_DIR, path)
```

`os.path.join` blindly appends the user-supplied `path`. If `path` starts with
`/`, Python discards `STORAGE_DIR` entirely and treats it as an absolute path.
If `path` contains `../`, the resolved location escapes the intended directory.

**Examples of malicious inputs:**

| Input              | Resolved path              |
|--------------------|---------------------------|
| `../README.md`     | one level above storage   |
| `../../etc/passwd` | system password file       |
| `/etc/shadow`      | absolute path, no join     |

**Fix:** Call `os.path.realpath` on the joined path and assert the result still
starts with the canonical `STORAGE_DIR` path. Reject anything that doesn't.

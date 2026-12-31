import json
from pathlib import Path

import pytest

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def cases(file_name):
    """Turn each JSON record into one test case, named by its "id"."""
    records = json.loads((DATA_DIR / file_name).read_text(encoding="utf-8"))
    return [pytest.param(record, id=record["id"]) for record in records]

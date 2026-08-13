import json
from pathlib import Path

import jsonschema
import pytest

SCHEMA_DIR = Path(__file__).parents[2] / "schemas" / "v1"


@pytest.mark.parametrize("path", sorted(SCHEMA_DIR.glob("*.schema.json")))
def test_schema_is_valid(path: Path) -> None:
    schema = json.loads(path.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator.check_schema(schema)


def test_search_request_accepts_minimal_request() -> None:
    schema = json.loads((SCHEMA_DIR / "search-request.schema.json").read_text())
    jsonschema.validate(
        {"schema_version": 1, "query": "dry kick", "providers": ["freesound"]}, schema
    )

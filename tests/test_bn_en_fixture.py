import json
from pathlib import Path

from indicvoicebench.records import validate_record

FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "bn_en" / "records.jsonl"


def load_rows() -> list[dict[str, object]]:
    lines = FIXTURE.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def test_bn_en_fixture_rows_are_valid_records() -> None:
    rows = load_rows()

    assert len(rows) == 5
    assert len({row["record_id"] for row in rows}) == len(rows)

    for row in rows:
        record = validate_record(row)
        assert record.language == "bn"
        assert record.dataset == "synthetic_bn_en_fixture"
        assert row["source"] == "synthetic"
        assert "romanized" not in row
        assert "english_gloss" not in row
        metadata = row["metadata"]
        assert isinstance(metadata, dict)
        assert metadata["source"] == "synthetic"
        assert metadata["code_switch_languages"] == ["en"]
        assert metadata["linguistic_review"] == "pending"
        romanized = metadata["romanized"]
        assert isinstance(romanized, str) and romanized.strip()
        gloss = metadata["english_gloss"]
        assert isinstance(gloss, str) and gloss.strip()

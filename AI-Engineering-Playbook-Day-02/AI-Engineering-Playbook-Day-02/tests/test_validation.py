import pytest
from ai_engineering_playbook.validation import TextRecord, ValidationError


def test_valid_record():
    assert TextRecord("doc-1", "content").record_id == "doc-1"


@pytest.mark.parametrize("record_id,text", [("", "x"), (" ", "x"), ("id", ""), ("id", " ")])
def test_blank_fields_rejected(record_id, text):
    with pytest.raises(ValidationError):
        TextRecord(record_id, text)

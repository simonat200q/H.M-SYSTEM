import pytest

from hostel import records


def test_split_record_drops_newline():
    assert records.split_record("101,B1,B2,B3,NOT,\n") == [
        "101",
        "B1",
        "B2",
        "B3",
        "NOT",
        "",
    ]


def test_split_record_without_newline():
    assert records.split_record("a,b") == ["a", "b"]


def test_format_record_adds_trailing_comma_and_newline():
    assert records.format_record(("101", "B1")) == "101,B1,\n"


def test_format_record_stringifies_values():
    assert records.format_record((101, 1)) == "101,1,\n"


def test_format_and_split_round_trip():
    fields = ["9876543210", "jason a", "lagos"]
    assert records.split_record(records.format_record(fields))[:-1] == fields


@pytest.mark.parametrize("line, blank", [("", True), ("\n", True), ("  \n", True), ("a\n", False)])
def test_is_blank(line, blank):
    assert records.is_blank(line) is blank

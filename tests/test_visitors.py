from hostel import visitors

STAMP = "16:45,2024-03-07"


def make_record(student="jason asemota", name="Peter"):
    return visitors.format_visitor_record(
        student_name=student,
        name=name,
        contact="9998887776",
        reason="family visit",
        address="lagos",
        timestamp=STAMP,
    )


def test_format_visitor_record_layout():
    assert make_record() == (
        "jason asemota,Peter,9998887776,family visit,lagos,16:45,2024-03-07,\n"
    )


def test_parse_visitor_line_round_trip():
    visitor = visitors.parse_visitor_line(make_record())
    assert visitor.student_name == "jason asemota"
    assert visitor.name == "Peter"
    assert visitor.contact == "9998887776"
    assert visitor.reason == "family visit"
    assert visitor.address == "lagos"
    assert visitor.visited_at == STAMP


def test_visitors_of_filters_by_student():
    lines = [
        make_record(student="jason asemota", name="Peter"),
        make_record(student="mary okoro", name="Ann"),
        make_record(student="jason asemota", name="Paul"),
    ]
    assert [v.name for v in visitors.visitors_of(lines, "jason asemota")] == ["Peter", "Paul"]


def test_visitors_of_unknown_student():
    assert visitors.visitors_of([make_record()], "nobody") == []

from hostel import leave

STAMP = "08:15,2024-03-07"


def make_record(student_id="9876543210", reason="wedding"):
    return leave.format_leave_record(
        student_id=student_id,
        name="jason asemota",
        room="101",
        mobile="9876543210",
        reason=reason,
        timestamp=STAMP,
        return_date="2024-03-12",
    )


def test_format_leave_record_layout():
    assert make_record() == (
        "9876543210,jason asemota,101,9876543210,wedding,08:15,2024-03-07,2024-03-12,\n"
    )


def test_parse_leave_line_round_trip():
    application = leave.parse_leave_line(make_record())
    assert application.student_id == "9876543210"
    assert application.name == "jason asemota"
    assert application.room == "101"
    assert application.mobile == "9876543210"
    assert application.reason == "wedding"
    assert application.applied_at == STAMP
    assert application.return_date == "2024-03-12"


def test_applications_of_filters_by_student_id():
    lines = [
        make_record(student_id="1", reason="wedding"),
        make_record(student_id="2", reason="exam"),
        make_record(student_id="1", reason="illness"),
    ]
    assert [a.reason for a in leave.applications_of(lines, "1")] == ["wedding", "illness"]


def test_applications_of_unknown_student():
    assert leave.applications_of([make_record()], "999") == []

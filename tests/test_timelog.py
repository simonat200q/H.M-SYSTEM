from hostel import timelog

OUT = "09:00,2024-03-07"
IN = "21:30,2024-03-07"


def test_format_outtime_record_uses_placeholders():
    line = timelog.format_outtime_record("9876543210", "market", OUT)
    assert line == "9876543210,market,09:00,2024-03-07,OUTTIME,REMARK\n"


def test_parse_outing_line_of_open_outing():
    outing = timelog.parse_outing_line(timelog.format_outtime_record("1", "market", OUT))
    assert outing.student_id == "1"
    assert outing.purpose == "market"
    assert outing.out_time == OUT
    assert outing.is_open


def test_parse_outing_line_of_closed_outing():
    outing = timelog.parse_outing_line("1,market,09:00,2024-03-07,21:30,2024-03-07,On Time,\n")
    assert not outing.is_open
    assert outing.intime == "21:30"


def test_find_open_outing():
    lines = [
        "1,market,09:00,2024-03-07,21:30,2024-03-07,On Time,\n",
        timelog.format_outtime_record("2", "class", OUT),
    ]
    assert timelog.find_open_outing(lines, "2").purpose == "class"


def test_find_open_outing_ignores_closed_entries():
    lines = ["1,market,09:00,2024-03-07,21:30,2024-03-07,On Time,\n"]
    assert timelog.find_open_outing(lines, "1") is None


def test_find_open_outing_for_unknown_id():
    assert timelog.find_open_outing([], "1") is None


def test_record_intime_closes_the_pending_outing():
    lines = [timelog.format_outtime_record("1", "market", OUT)]
    updated, closed = timelog.record_intime(lines, "1", IN, "Late")
    assert closed
    assert updated == ["1,market,09:00,2024-03-07,21:30,2024-03-07,Late\n"]


def test_record_intime_leaves_other_students_untouched():
    lines = [
        timelog.format_outtime_record("1", "market", OUT),
        timelog.format_outtime_record("2", "class", OUT),
    ]
    updated, closed = timelog.record_intime(lines, "2", IN, "On Time")
    assert closed
    assert updated[0] == lines[0]
    assert "On Time" in updated[1]


def test_record_intime_closes_only_the_first_pending_outing():
    lines = [
        timelog.format_outtime_record("1", "market", OUT),
        timelog.format_outtime_record("1", "class", OUT),
    ]
    updated, _ = timelog.record_intime(lines, "1", IN, "Late")
    assert "Late" in updated[0]
    assert updated[1] == lines[1]


def test_record_intime_reports_when_nothing_is_pending():
    lines = ["1,market,09:00,2024-03-07,21:30,2024-03-07,On Time,\n"]
    updated, closed = timelog.record_intime(lines, "1", IN, "Late")
    assert not closed
    assert updated == lines


def test_closed_outing_is_not_found_again():
    lines = [timelog.format_outtime_record("1", "market", OUT)]
    updated, _ = timelog.record_intime(lines, "1", IN, "Late")
    assert timelog.find_open_outing(updated, "1") is None

import pytest

from hostel import students

STAMP = "10:00,2024-03-07"


def make_record(contact="9876543210", first="Jason", room="101", bed="B1", workplace="Acme"):
    return students.format_student_record(
        contact=contact,
        first_name=first,
        last_name="Asemota",
        father_name="Peter",
        mother_name="Mary",
        dob="2000-01-01",
        email="Jason@Example.COM",
        workplace=workplace,
        vehicle="MH20EU9295",
        bed=bed,
        room_no=room,
        timestamp=STAMP,
    )


def test_format_student_record_layout():
    assert make_record() == (
        "9876543210,Jason asemota,peter,mary,2000-01-01,Jason@Example.COM,"
        "acme,mh20eu9295,10:00,2024-03-07,B1,101,\n"
    )


def test_format_student_record_normalises_case():
    line = students.format_student_record(
        contact="9876543210",
        first_name="Jason",
        last_name="ASEMOTA",
        father_name="PETER",
        mother_name="MARY",
        dob="2000-01-01",
        email="Jason@Example.COM",
        workplace="ACME",
        vehicle="mh20eu9295",
        bed="b1",
        room_no="A101",
        timestamp=STAMP,
    )
    fields = line.split(",")
    assert fields[1] == "Jason asemota"
    assert fields[5] == "Jason@Example.COM"
    assert fields[10] == "B1"
    assert fields[11] == "a101"


def test_parse_student_line_round_trip():
    student = students.parse_student_line(make_record())
    assert student.contact == "9876543210"
    assert student.name == "Jason asemota"
    assert student.workplace == "acme"
    assert student.bed == "B1"
    assert student.room == "101"


def test_all_students_preserves_file_order():
    lines = [make_record(contact="1"), make_record(contact="2")]
    assert [student.contact for student in students.all_students(lines)] == ["1", "2"]


def test_all_students_of_empty_file():
    assert students.all_students([]) == []


def test_students_in_room_filters_by_exact_room():
    lines = [
        make_record(contact="1", room="101"),
        make_record(contact="2", room="102"),
        make_record(contact="3", room="101"),
    ]
    assert [s.contact for s in students.students_in_room(lines, "101")] == ["1", "3"]
    assert students.students_in_room(lines, "10") == []


def test_find_student_returns_first_match():
    lines = [make_record(contact="1", first="Jason"), make_record(contact="2", first="Jason")]
    assert students.find_student(lines, "Jason asemota").contact == "1"


def test_find_student_returns_none_for_unknown_name():
    assert students.find_student([make_record()], "Nobody") is None


@pytest.mark.parametrize("name", ["Jason", "asemota", ""])
def test_find_student_requires_full_name(name):
    assert students.find_student([make_record()], name) is None

import pytest

from hostel import rooms


@pytest.mark.parametrize(
    "gender, labels",
    [
        (rooms.MALE, ("B1", "B2", "B3")),
        (rooms.FEMALE, ("G1", "G2", "G3")),
        (rooms.OTHER, ("O1", "O2", "O3")),
        (99, ("B1", "B2", "B3")),
    ],
)
def test_bed_labels(gender, labels):
    assert rooms.bed_labels(gender) == labels


@pytest.mark.parametrize(
    "gender, name",
    [
        (rooms.MALE, "room_info_boys.txt"),
        (rooms.FEMALE, "room_info_girls.txt"),
        (rooms.OTHER, "room_info_others.txt"),
        (7, "room_info_boys.txt"),
    ],
)
def test_room_file(gender, name):
    assert rooms.room_file(gender) == name


def test_format_room_record_starts_fully_vacant():
    assert rooms.format_room_record("101", rooms.FEMALE) == "101,G1,G2,G3,NOT,\n"


def test_parse_room_line():
    room = rooms.parse_room_line("101,9876543210,B2,B3,10:00,2024-03-07,\n")
    assert room.room_no == "101"
    assert room.beds == ("9876543210", "B2", "B3")
    assert room.occupied_since == "10:00"


def test_parse_room_line_without_occupancy_field():
    assert rooms.parse_room_line("101,B1,B2,B3").occupied_since == rooms.VACANT


def test_free_and_display_beds():
    room = rooms.parse_room_line("101,9876543210,B2,B3,NOT,\n")
    assert room.free_beds(rooms.MALE) == ("B2", "B3")
    assert room.display_beds(rooms.MALE) == ("NA", "B2", "B3")


def test_free_beds_are_gender_specific():
    room = rooms.parse_room_line("101,B1,B2,B3,NOT,\n")
    assert room.free_beds(rooms.MALE) == ("B1", "B2", "B3")
    assert room.free_beds(rooms.FEMALE) == ()
    assert room.display_beds(rooms.FEMALE) == ("NA", "NA", "NA")


def test_room_exists():
    lines = ["101,B1,B2,B3,NOT,\n", "102,B1,B2,B3,NOT,\n"]
    assert rooms.room_exists(lines, "102")
    assert not rooms.room_exists(lines, "103")
    assert not rooms.room_exists([], "101")


def test_available_rooms_skips_full_rooms_and_keeps_order():
    lines = [
        "101,B1,B2,B3,NOT,\n",
        "102,111,222,333,10:00,2024-03-07,\n",
        "103,111,B2,B3,10:00,2024-03-07,\n",
    ]
    available = rooms.available_rooms(lines, rooms.MALE)
    assert [room.room_no for room in available] == ["101", "103"]


def test_available_rooms_empty_when_no_records():
    assert rooms.available_rooms([], rooms.OTHER) == []


def test_assign_bed_replaces_label_with_occupant_and_stamps_date():
    lines = ["101,B1,B2,B3,NOT,\n", "102,B1,B2,B3,NOT,\n"]
    updated, assigned = rooms.assign_bed(lines, "102", "B2", "9876543210", "10:00,2024-03-07")
    assert assigned
    assert updated[0] == lines[0]
    assert updated[1] == "102,B1,9876543210,B3,10:00,2024-03-07,\n"


def test_assign_bed_reports_failure_for_taken_bed():
    lines = ["101,111,B2,B3,10:00,2024-03-07,\n"]
    updated, assigned = rooms.assign_bed(lines, "101", "B1", "222", "11:00,2024-03-07")
    assert not assigned
    assert updated == lines


def test_assign_bed_reports_failure_for_unknown_room():
    lines = ["101,B1,B2,B3,NOT,\n"]
    updated, assigned = rooms.assign_bed(lines, "999", "B1", "222", "11:00,2024-03-07")
    assert not assigned
    assert updated == lines


def test_assign_bed_only_fills_the_first_matching_room():
    lines = ["101,B1,B2,B3,NOT,\n", "101,B1,B2,B3,NOT,\n"]
    updated, assigned = rooms.assign_bed(lines, "101", "B1", "222", "11:00,2024-03-07")
    assert assigned
    assert updated[0].startswith("101,222,")
    assert updated[1] == lines[1]


def test_assigned_bed_is_no_longer_available():
    lines = ["101,B1,B2,B3,NOT,\n"]
    updated, _ = rooms.assign_bed(lines, "101", "B1", "222", "11:00,2024-03-07")
    assert rooms.available_rooms(updated, rooms.MALE)[0].free_beds(rooms.MALE) == ("B2", "B3")

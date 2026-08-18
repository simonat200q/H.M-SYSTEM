from datetime import datetime

from hostel import timeutil


def test_now_stamp_formats_given_moment():
    assert timeutil.now_stamp(datetime(2024, 3, 7, 9, 5)) == "09:05,2024-03-07"


def test_now_stamp_defaults_to_current_time():
    stamp = timeutil.now_stamp()
    time_part, date_part = stamp.split(",")
    assert datetime.strptime(date_part, "%Y-%m-%d")
    assert datetime.strptime(time_part, "%H:%M")


def test_stamp_occupies_two_record_fields():
    assert timeutil.now_stamp(datetime(2024, 12, 31, 23, 59)).count(",") == 1

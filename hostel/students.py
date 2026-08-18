"""Student records.

Stored as ``contact,name,father,mother,dob,email,workplace,vehicle,HH:MM,
YYYY-MM-DD,bed,room,`` - the registration timestamp spans two fields because
it contains a comma.
"""

from dataclasses import dataclass

from .records import format_record, split_record

CONTACT = 0
NAME = 1
FATHER = 2
MOTHER = 3
DOB = 4
EMAIL = 5
WORKPLACE = 6
VEHICLE = 7
ADDED_AT = 8
BED = 10
ROOM = 11


@dataclass(frozen=True)
class Student:
    contact: str
    name: str
    workplace: str
    bed: str
    room: str


def format_student_record(
    contact,
    first_name,
    last_name,
    father_name,
    mother_name,
    dob,
    email,
    workplace,
    vehicle,
    bed,
    room_no,
    timestamp,
):
    """Build the line stored for a newly registered student.

    Names and free text fields are normalised to lower case and the bed to
    upper case, matching what the form used to write.
    """
    return format_record(
        (
            contact.lower(),
            "{} {}".format(first_name, last_name.lower()),
            father_name.lower(),
            mother_name.lower(),
            dob.lower(),
            email,
            workplace.lower(),
            vehicle.lower(),
            timestamp.lower(),
            bed.upper(),
            room_no.lower(),
        )
    )


def parse_student_line(line):
    fields = split_record(line)
    return Student(
        contact=fields[CONTACT],
        name=fields[NAME],
        workplace=fields[WORKPLACE],
        bed=fields[BED],
        room=fields[ROOM],
    )


def all_students(lines):
    return [parse_student_line(line) for line in lines]


def students_in_room(lines, room_no):
    return [student for student in all_students(lines) if student.room == room_no]


def find_student(lines, name):
    """First student whose stored name matches ``name`` exactly."""
    for student in all_students(lines):
        if student.name == name:
            return student
    return None

"""Room records: ``room_no,bed1,bed2,bed3,occupied_since,``

A bed field holds its own label (``B1``/``G1``/``O1`` ...) while the bed is
free, and the occupant hostel id once it is allotted.
"""

from dataclasses import dataclass

from .records import format_record, split_record
from .storage import ROOM_FILE_BOYS, ROOM_FILE_GIRLS, ROOM_FILE_OTHERS

MALE = 1
FEMALE = 2
OTHER = 0

VACANT = "NOT"
TAKEN = "NA"

_BED_LABELS = {
    MALE: ("B1", "B2", "B3"),
    FEMALE: ("G1", "G2", "G3"),
    OTHER: ("O1", "O2", "O3"),
}
_ROOM_FILES = {
    MALE: ROOM_FILE_BOYS,
    FEMALE: ROOM_FILE_GIRLS,
    OTHER: ROOM_FILE_OTHERS,
}


@dataclass(frozen=True)
class Room:
    room_no: str
    beds: tuple
    occupied_since: str

    def free_beds(self, gender):
        labels = bed_labels(gender)
        return tuple(bed for bed, label in zip(self.beds, labels) if bed == label)

    def display_beds(self, gender):
        """Bed labels for free beds and ``NA`` for the allotted ones."""
        labels = bed_labels(gender)
        return tuple(
            label if bed == label else TAKEN for bed, label in zip(self.beds, labels)
        )


def bed_labels(gender):
    """Bed labels of a gender, falling back to the boys hostel labels."""
    return _BED_LABELS.get(gender, _BED_LABELS[MALE])


def room_file(gender):
    """Record file of a gender, falling back to the boys hostel file."""
    return _ROOM_FILES.get(gender, _ROOM_FILES[MALE])


def format_room_record(room_no, gender):
    """Build the line stored for a newly added, fully vacant room."""
    return format_record((room_no,) + bed_labels(gender) + (VACANT,))


def parse_room_line(line):
    fields = split_record(line)
    return Room(
        room_no=fields[0],
        beds=tuple(fields[1:4]),
        occupied_since=fields[4] if len(fields) > 4 else VACANT,
    )


def parse_rooms(lines):
    return [parse_room_line(line) for line in lines]


def room_exists(lines, room_no):
    return any(room.room_no == room_no for room in parse_rooms(lines))


def available_rooms(lines, gender):
    """Rooms with at least one free bed, in file order."""
    return [room for room in parse_rooms(lines) if room.free_beds(gender)]


def assign_bed(lines, room_no, bed, occupant_id, timestamp):
    """Allot ``bed`` of ``room_no`` to ``occupant_id``.

    Returns the updated lines and whether the bed was free to be allotted.
    """
    updated = []
    assigned = False
    for line in lines:
        room = parse_room_line(line)
        if not assigned and room.room_no == room_no and bed in room.beds:
            beds = tuple(occupant_id if b == bed else b for b in room.beds)
            updated.append(format_record((room.room_no,) + beds + (timestamp,)))
            assigned = True
        else:
            updated.append(line)
    return updated, assigned

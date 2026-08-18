"""File based persistence for the hostel records."""

import os

INOUT_FILE = "inouttime.txt"
LEAVE_FILE = "leave_applications.txt"
STUDENT_FILE = "student_info.txt"
VISITOR_FILE = "visitor_info.txt"
ROOM_FILE_BOYS = "room_info_boys.txt"
ROOM_FILE_GIRLS = "room_info_girls.txt"
ROOM_FILE_OTHERS = "room_info_others.txt"

DATA_FILES = (
    INOUT_FILE,
    LEAVE_FILE,
    ROOM_FILE_BOYS,
    ROOM_FILE_GIRLS,
    STUDENT_FILE,
    ROOM_FILE_OTHERS,
    VISITOR_FILE,
)


class DataStore:
    """Reads and writes the record files inside a single directory."""

    def __init__(self, directory="."):
        self.directory = str(directory)

    def path(self, name):
        return os.path.join(self.directory, name)

    def ensure_files(self):
        """Create any missing record file and return the ones created."""
        created = []
        if self.directory and not os.path.isdir(self.directory):
            os.makedirs(self.directory)
        for name in DATA_FILES:
            target = self.path(name)
            if not os.path.exists(target):
                with open(target, "x"):
                    pass
                created.append(name)
        return created

    def read_lines(self, name):
        """Return the non blank lines of a record file, or [] when missing."""
        try:
            with open(self.path(name), "r") as handle:
                return [line for line in handle.readlines() if line.strip()]
        except FileNotFoundError:
            return []

    def write_lines(self, name, lines):
        with open(self.path(name), "w") as handle:
            handle.writelines(lines)

    def append_line(self, name, line):
        with open(self.path(name), "a") as handle:
            handle.write(line)

"""In/out time records: ``id,purpose,HH:MM,YYYY-MM-DD,intime,remark``

A fresh outing is written with the ``OUTTIME`` and ``REMARK`` placeholders,
which are replaced when the student returns.
"""

from dataclasses import dataclass

from .records import split_record

OPEN_INTIME = "OUTTIME"
OPEN_REMARK = "REMARK"

REMARKS = ("Before Time", "On Time", "Late")


@dataclass(frozen=True)
class Outing:
    student_id: str
    purpose: str
    out_time: str
    intime: str
    remark: str

    @property
    def is_open(self):
        return self.intime == OPEN_INTIME


def format_outtime_record(student_id, purpose, timestamp):
    """Build the line stored when a student leaves the hostel."""
    return "{},{},{},{},{}\n".format(
        student_id, purpose, timestamp, OPEN_INTIME, OPEN_REMARK
    )


def parse_outing_line(line):
    fields = split_record(line)
    return Outing(
        student_id=fields[0],
        purpose=fields[1],
        out_time="{},{}".format(fields[2], fields[3]),
        intime=fields[4] if len(fields) > 4 else "",
        remark=fields[5] if len(fields) > 5 else "",
    )


def find_open_outing(lines, student_id):
    """The pending outing of a student, or None when there is none."""
    for line in lines:
        outing = parse_outing_line(line)
        if outing.student_id == student_id and outing.is_open:
            return outing
    return None


def record_intime(lines, student_id, timestamp, remark):
    """Close the pending outing of a student.

    Returns the updated lines and whether a pending outing was found.
    """
    updated = []
    closed = False
    for line in lines:
        outing = parse_outing_line(line)
        if not closed and outing.student_id == student_id and outing.is_open:
            updated.append(
                "{},{},{},{},{}\n".format(
                    outing.student_id,
                    outing.purpose,
                    outing.out_time,
                    timestamp,
                    remark,
                )
            )
            closed = True
        else:
            updated.append(line)
    return updated, closed

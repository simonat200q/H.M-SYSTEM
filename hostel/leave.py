"""Leave applications: ``id,name,room,mobile,reason,HH:MM,YYYY-MM-DD,return,``"""

from dataclasses import dataclass

from .records import format_record, split_record


@dataclass(frozen=True)
class LeaveApplication:
    student_id: str
    name: str
    room: str
    mobile: str
    reason: str
    applied_at: str
    return_date: str


def format_leave_record(
    student_id, name, room, mobile, reason, timestamp, return_date
):
    return format_record(
        (student_id, name, room, mobile, reason, timestamp, return_date)
    )


def parse_leave_line(line):
    fields = split_record(line)
    return LeaveApplication(
        student_id=fields[0],
        name=fields[1],
        room=fields[2],
        mobile=fields[3],
        reason=fields[4],
        applied_at="{},{}".format(fields[5], fields[6]),
        return_date=fields[7],
    )


def applications_of(lines, student_id):
    return [
        application
        for application in (parse_leave_line(line) for line in lines)
        if application.student_id == student_id
    ]

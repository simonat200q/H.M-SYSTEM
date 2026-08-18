"""Visitor records: ``student,name,contact,reason,address,HH:MM,YYYY-MM-DD,``"""

from dataclasses import dataclass

from .records import format_record, split_record


@dataclass(frozen=True)
class Visitor:
    student_name: str
    name: str
    contact: str
    reason: str
    address: str
    visited_at: str


def format_visitor_record(student_name, name, contact, reason, address, timestamp):
    return format_record((student_name, name, contact, reason, address, timestamp))


def parse_visitor_line(line):
    fields = split_record(line)
    return Visitor(
        student_name=fields[0],
        name=fields[1],
        contact=fields[2],
        reason=fields[3],
        address=fields[4],
        visited_at="{},{}".format(fields[5], fields[6]),
    )


def visitors_of(lines, student_name):
    return [
        visitor
        for visitor in (parse_visitor_line(line) for line in lines)
        if visitor.student_name == student_name
    ]

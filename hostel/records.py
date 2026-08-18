"""Helpers for the flat comma separated record files."""


def split_record(line):
    """Split a stored line into its comma separated fields."""
    return line.rstrip("\n").split(",")


def format_record(fields):
    """Join fields into a stored line, keeping the trailing comma format."""
    return ",".join(str(field) for field in fields) + ",\n"


def is_blank(line):
    """Return True for empty or whitespace only lines."""
    return not line.strip()

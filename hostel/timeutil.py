"""Timestamps used throughout the stored records."""

from datetime import datetime

TIMESTAMP_FORMAT = "%H:%M,%Y-%m-%d"


def now_stamp(now=None):
    """Return the current time as ``HH:MM,YYYY-MM-DD``.

    The stored format contains a comma, so a timestamp always occupies two
    comma separated fields inside a record.
    """
    moment = now if now is not None else datetime.now()
    return moment.strftime(TIMESTAMP_FORMAT)

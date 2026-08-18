"""Warden login check."""

ADMIN_USERNAME = "ASEMOTA JASON"
ADMIN_PASSWORD = "PASSWORD1"


def check_credentials(username, password):
    """Return True when the given credentials belong to the warden account."""
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD

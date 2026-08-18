import pytest

from hostel import auth


def test_correct_credentials_are_accepted():
    assert auth.check_credentials(auth.ADMIN_USERNAME, auth.ADMIN_PASSWORD)


@pytest.mark.parametrize(
    "username, password",
    [
        ("ASEMOTA JASON", "password1"),
        ("asemota jason", "PASSWORD1"),
        ("ASEMOTA JASON ", "PASSWORD1"),
        ("", ""),
        ("ASEMOTA JASON", ""),
    ],
)
def test_wrong_credentials_are_rejected(username, password):
    assert not auth.check_credentials(username, password)

import pytest
from freezegun import freeze_time
from project.src.verification.verify_base import verify_token

from .config import (INVALID_CLIENTID_TOKEN_TESTCASES,
                     INVALID_KID_TOKEN_TESTCASES,
                     INVALID_SIGNATURE_TOKEN_TESTCASES,
                     MALFORMED_TOKEN_TESTCASES, NO_TOKEN_TESTCASES,
                     PERMISSIONS_TESTCASES, TOKEN_EXPIRED_TESTCASES,
                     VALID_TOKEN_TESTCASES)


# Future: If/when we do include permission scopes, the verify function should return more than just a true/false
@pytest.mark.parametrize("token, request_method, expected", NO_TOKEN_TESTCASES)
def test_no_token(token, request_method, expected):
    assert (
        verify_token(token, request_method) == expected
    ), "Non-existent tokens should return False"


@pytest.mark.parametrize("token, request_method, expected", MALFORMED_TOKEN_TESTCASES)
def test_malformed_token(token, request_method, expected):
    assert verify_token(token, request_method) == expected, "Malformed tokens return False"


@pytest.mark.parametrize("token, request_method, expected", INVALID_KID_TOKEN_TESTCASES)
def test_token_wrong_kid(token, request_method, expected):
    assert (
        verify_token(token, request_method) == expected
    ), "Tokens with a kid that does not exist should return False"


@pytest.mark.parametrize("token, request_method, expected", INVALID_SIGNATURE_TOKEN_TESTCASES)
def test_token_wrong_signature(token, request_method, expected):
    assert (
        verify_token(token, request_method) == expected
    ), "Modified tokens (resulting in an invalid signature) should return False"


@pytest.mark.parametrize(
    "token, request_method, expected",
    TOKEN_EXPIRED_TESTCASES,
)
@freeze_time(
    "2025-01-01"
)  # Mocks the datetime to 2025, while the token itself has an exp of 3/6/2024 ^
def test_token_expired(token, request_method, expected):
    assert (
        verify_token(token, request_method) == expected
    ), "Modified tokens (resulting in an invalid signature) should return False"


@pytest.mark.parametrize("token, request_method, expected", INVALID_CLIENTID_TOKEN_TESTCASES)
@freeze_time(
    "2024-06-03"
)  # Mocks the datetime to 3/6/2024 so that the token passes the exp test
def test_token_wrong_clientID(mocker, token, request_method, expected):
    # Mocks the client ID to be something random
    mocker.patch("project.src.verification.verify_base.CLIENT_IDS", new_value=[""])
    assert (
        verify_token(token, request_method) == expected
    ), "Tokens not issued for the current client_id return False"


@pytest.mark.parametrize(
    "token, request_method, expected",
    VALID_TOKEN_TESTCASES,
)
@freeze_time(
    "2024-06-03"
)  # Mocks the datetime to 3/6/2024 so that the token passes the exp test
def test_token_valid(token, request_method, expected):
    assert verify_token(token, request_method) == expected, "Valid token should pass the test"


@pytest.mark.parametrize("token, request_method, expected", PERMISSIONS_TESTCASES)
@freeze_time(
    "2024-06-03"
)  # Mocks the datetime to 3/6/2024 so that the token passes the exp test
def test_permissions(token, request_method, expected):
    assert (
        verify_token(token, request_method) == expected
    ), "Valid permissions and method should return True, otherwise False"

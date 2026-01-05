import pytest
from fastapi import Request, Response
from fastapi.testclient import TestClient
from freezegun import freeze_time
from project.main import app, verify

from . import config


class TestMain:
    @pytest.fixture(autouse=True)
    def init_fastapi(self):
        pytest.client = TestClient(app)
        yield

    def test_healthcheck(self):
        response = pytest.client.get("/health")
        assert response.status_code == 200, "Status code should be 200"

        assert response.json() == {
            "status": "healthy!"
        }, "Health endpoint text should be correct"

    def test_verify_route(self):

        all_attributes = dir(
            config
        )  # Get all attributes (variables) inside a module - there are some unwanted default attribute names here
        testcases_variables = [
            getattr(config, attr)
            for attr in all_attributes
            if attr.endswith("TESTCASES")
        ]  # Filter unwanted attributes out
        # Invalid tests, should return 401 for an invalid token and 200 for a valid token
        # Future: If/when we do include permission scopes, the verify function should return more than just a true/false
        for testcases in testcases_variables:
            for test in testcases:
                pytest.client.cookies = {"access_token": test[0]}
                status_code_to_assert = None
                response = None

                if (
                    test[1] == True
                ):  # We need to mock the request and call the "verify" endpoint function directly
                    # since we need to mock the timing directly in order for a success
                    status_code_to_assert = 200
                    mock_request = Request(
                        scope={
                            "type": "http",
                            "method": "POST",
                            "headers": [
                                (
                                    b"cookie",
                                    f"access_token={test[0]}".encode(),
                                ),  # Set the access_token cookie
                                (b"x-original-method", b"POST"),
                            ],
                        }
                    )

                    # Create a mock Response object for the verify function to modify
                    response = Response()
                    with freeze_time("2024-06-03"):
                        verify(mock_request, response)
                else:
                    status_code_to_assert = 401
                    response = pytest.client.post("/verify")
                print(response)
                assert (
                    response.status_code == status_code_to_assert
                ), f"Status code should be {status_code_to_assert}"

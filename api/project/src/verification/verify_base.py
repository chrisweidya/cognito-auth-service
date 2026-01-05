# Copyright 2017-2019 Amazon.com, Inc. or its affiliates. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License"). You may not use this file
# except in compliance with the License. A copy of the License is located at
#
#     http://aws.amazon.com/apache2.0/
#
# or in the "license" file accompanying this file. This file is distributed on an "AS IS"
# BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations under the License.

# ==========================
# For IMDA Developers: This file was taken from https://github.com/awslabs/aws-support-tools/blob/master/Cognito/decode-verify-jwt/decode-verify-jwt.py
# and modified to just be a true/false based on whether the token is valid.
# ==========================

import json
import os
import time
import traceback
import urllib.request
from enum import Enum

from authlib.jose import jwt
from src.utils.logging import logger


class Permissions(Enum):
    READ = "query:read"
    WRITE = "query:write"


request_method_permission_map = {
    "GET": Permissions.READ.value,
    "POST": Permissions.WRITE.value,
    "PUT": Permissions.WRITE.value,
    "DELETE": Permissions.WRITE.value,
    "PATCH": Permissions.WRITE.value,
}

# Downloads public keys for verification later ob
# instead of re-downloading the public keys every time
# we download them only on cold start
# https://aws.amazon.com/blogs/compute/container-reuse-in-lambda/
keys_url = f"https://cognito-idp.ap-southeast-1.amazonaws.com/{os.getenv('USER_POOL_ID')}/.well-known/jwks.json"

with urllib.request.urlopen(keys_url) as f:
    response = f.read()
keys = json.loads(response.decode("utf-8"))["keys"]
key_dictionary = {}
for key in keys:
    key_dictionary[key["kid"]] = key
CLIENT_IDS = set(os.getenv("CLIENT_IDS").split(","))


def load_key(header, payload):
    kid = header["kid"]
    return key_dictionary[kid]


def has_access(claims, request_method):
    # Retrieve permissions from claims
    valid_permissions = [Permissions.READ.value, Permissions.WRITE.value]
    user_permissions_set = {
        permission for permission in valid_permissions if claims.get(permission)
    }

    # Check access for the given method
    required_permission = request_method_permission_map.get(request_method)

    # Return True if the user has the required permission, False otherwise or if method doesn't exist
    return required_permission in user_permissions_set if required_permission else False


# Future: If/when we do include permission scopes, the verify function should return more than just a true/false
def verify_token(token: str, request_method: str) -> bool:
    logger.debug("Verifying Token")
    try:
        # 1. Reject if no cookie "access_token" is set
        if not token:
            return False

        # 2. Check kid, verifiy signature of JWT
        claims = jwt.decode(token, key=load_key)
        # If the verification succeeds, `claims` will contain the decoded claims

        # 3. Verifiy token expiry
        if time.time() > claims["exp"]:
            logger.info("Token is expired")
            return False

        # 4. Verify token client_id
        if claims["client_id"] not in CLIENT_IDS:
            logger.info("Token was not issued for this audience")
            return False

        # 5. Verify claims
        if not has_access(claims, request_method):
            logger.info("Insufficient permissions")
            return False

        return True

    except Exception:
        logger.error(repr(traceback.format_exc()))

    return False

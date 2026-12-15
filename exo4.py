# Exercise 04 - Part B: Local SSO Simulation

import secrets
import time
import hmac
import hashlib

# Fictitious user database
users = {
    "student01": {
        "password_hash": hashlib.sha256(
            b"TestPassword123"
        ).digest()
    }
}

# Active sessions
sessions = {}

SESSION_DURATION = 60


# Identity Provider
def identity_provider(username, password):

    if username not in users:
        print("Authentication failed: Unknown user.")
        return None

    entered_hash = hashlib.sha256(
        password.encode()
    ).digest()

    stored_hash = users[username]["password_hash"]

    if not hmac.compare_digest(entered_hash, stored_hash):
        print("Authentication failed: Incorrect password.")
        return None

    token = secrets.token_urlsafe(32)

    sessions[token] = {
        "username": username,
        "expires": time.time() + SESSION_DURATION
    }

    print("Login successful.")
    print("Session created.")

    return token


# Verify session
def verify_session(token):

    if not token or token not in sessions:
        return False

    session = sessions[token]

    if time.time() >= session["expires"]:
        del sessions[token]
        return False

    return True


# Moodle Service Provider
def access_moodle(token):

    if verify_session(token):
        print("Moodle: Access granted.")
    else:
        print("Moodle: Access denied.")


# Library Service Provider
def access_library(token):

    if verify_session(token):
        print("Library Portal: Access granted.")
    else:
        print("Library Portal: Access denied.")


# Test SSO
token = identity_provider(
    "student01",
    "TestPassword123"
)

print("\nAccessing services:")

access_moodle(token)
access_library(token)

# Test invalid token
print("\nTesting invalid token:")
access_moodle("invalid_token")

# Test missing token
print("\nTesting missing token:")
access_library(None)

# Test expired token
print("\nTesting expired token:")

if token in sessions:
    sessions[token]["expires"] = time.time() - 1

access_moodle(token)

# Exercise 04 - Part C: Identity Federation

import time

# Trusted Identity Providers
trusted_issuers = [
    "University_A"
]

# Service Provider identifier
service_audience = "University_B_Library"


# Create an identity assertion
def create_assertion(
    user_id,
    issuer,
    audience,
    expiration
):
    return {
        "user_id": user_id,
        "issuer": issuer,
        "audience": audience,
        "expiration": expiration
    }


# Validate identity assertion
def validate_assertion(assertion):

    # Check issuer
    if assertion["issuer"] not in trusted_issuers:
        print("Access denied: Unknown issuer.")
        return False

    # Check audience
    if assertion["audience"] != service_audience:
        print("Access denied: Incorrect audience.")
        return False

    # Check expiration
    if time.time() >= assertion["expiration"]:
        print("Access denied: Assertion expired.")
        return False

    print(
        "Access granted to:",
        assertion["user_id"]
    )

    return True


# Test 1: Valid assertion
valid_assertion = create_assertion(
    "student_A01",
    "University_A",
    "University_B_Library",
    time.time() + 300
)

print("Test 1: Valid assertion")
validate_assertion(valid_assertion)


# Test 2: Unknown issuer
unknown_issuer = create_assertion(
    "student_A01",
    "Unknown_University",
    "University_B_Library",
    time.time() + 300
)

print("\nTest 2: Unknown issuer")
validate_assertion(unknown_issuer)


# Test 3: Incorrect audience
incorrect_audience = create_assertion(
    "student_A01",
    "University_A",
    "University_B_Moodle",
    time.time() + 300
)

print("\nTest 3: Incorrect audience")
validate_assertion(incorrect_audience)


# Test 4: Expired assertion
expired_assertion = create_assertion(
    "student_A01",
    "University_A",
    "University_B_Library",
    time.time() - 100
)

print("\nTest 4: Expired assertion")
validate_assertion(expired_assertion)
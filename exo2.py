# Exercise 02 - Part A: Password Authentication

import hashlib
import secrets
import hmac

# Fictitious account
username = "student01"

# Test password only
test_password = "University@123"

# Generate random salt
salt = secrets.token_bytes(16)

# Number of iterations
iterations = 600000

# Derive password hash
password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    test_password.encode(),
    salt,
    iterations
)

# Verification function
def verify_password(password, stored_salt, stored_hash):
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        stored_salt,
        iterations
    )

    return hmac.compare_digest(new_hash, stored_hash)


# Tests
print("Correct password:",
      verify_password("University@123", salt, password_hash))

print("Incorrect password:",
      verify_password("WrongPassword", salt, password_hash))

# Exercise 02 - Part B: OTP Simulation

import secrets

def otp_verification():
    # Generate a six-digit OTP
    otp = f"{secrets.randbelow(1000000):06d}"

    print("OTP sent to the user:", otp)

    attempts = 0
    max_attempts = 3
    used = False

    while attempts < max_attempts:

        entered_code = input("Enter OTP: ")
        attempts += 1

        if used:
            print("OTP has already been used.")
            return False

        if entered_code == otp:
            used = True
            print("OTP verified successfully!")
            return True

        print("Incorrect OTP.")

    print("Maximum attempts reached.")
    return False


# Run OTP verification
otp_verification()

# Exercise 02 - Part C: MFA

import hashlib
import secrets
import hmac

# Create fictitious account
stored_salt = secrets.token_bytes(16)
iterations = 600000

correct_password = "University@123"

stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    correct_password.encode(),
    stored_salt,
    iterations
)


def verify_password(password):
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        stored_salt,
        iterations
    )

    return hmac.compare_digest(new_hash, stored_hash)


def verify_otp(entered_otp, generated_otp, already_used=False):
    if already_used:
        return False

    return hmac.compare_digest(
        entered_otp,
        generated_otp
    )


def authenticate(password, entered_otp, generated_otp):
    password_ok = verify_password(password)

    if not password_ok:
        print("Authentication failed: Incorrect password.")
        return False

    otp_ok = verify_otp(entered_otp, generated_otp)

    if not otp_ok:
        print("Authentication failed: Incorrect OTP.")
        return False

    print("Authentication successful. Access granted!")
    return True


# Generate a test OTP
otp = f"{secrets.randbelow(1000000):06d}"

print("Generated test OTP:", otp)

# Test 1: Correct password and correct OTP
print("\nTest 1:")
authenticate("University@123", otp, otp)

# Test 2: Correct password and incorrect OTP
print("\nTest 2:")
authenticate("University@123", "000000", otp)

# Test 3: Incorrect password and correct OTP
print("\nTest 3:")
authenticate("WrongPassword", otp, otp)
# Exercise 01 - Part A: DAC

# Users
users = ["Alice", "Bob", "Charlie"]

# Resource and owner
resources = {
    "grades.txt": {
        "owner": "Alice",
        "permissions": {}
    }
}

def grant_access(owner, resource, user, permission):
    if resource not in resources:
        print("Resource does not exist.")
        return False

    if resources[resource]["owner"] != owner:
        print("Access denied: Only the owner can grant permissions.")
        return False

    if user not in users:
        print("Unknown user.")
        return False

    if permission not in ["read", "write"]:
        print("Invalid permission.")
        return False

    resources[resource]["permissions"].setdefault(user, set()).add(permission)

    print(f"{permission} permission granted to {user}.")
    return True


def check_dac_access(user, resource, permission):
    if resource not in resources:
        return False

    if user not in users:
        return False

    if resources[resource]["owner"] == user:
        return True

    permissions = resources[resource]["permissions"]

    return permission in permissions.get(user, set())


# Tests
print("Before granting permission:")

print("Bob read:", check_dac_access("Bob", "grades.txt", "read"))
print("Charlie write:", check_dac_access("Charlie", "grades.txt", "write"))

print("\nGranting permissions:")

grant_access("Alice", "grades.txt", "Bob", "read")
grant_access("Alice", "grades.txt", "Charlie", "write")

print("\nAfter granting permission:")

print("Bob read:", check_dac_access("Bob", "grades.txt", "read"))
print("Bob write:", check_dac_access("Bob", "grades.txt", "write"))
print("Charlie write:", check_dac_access("Charlie", "grades.txt", "write"))

# Exercise 01 - Part B: RBAC

roles = {
    "Student": [
        "view_courses",
        "submit_assignment"
    ],

    "Teacher": [
        "view_courses",
        "submit_assignment",
        "view_grades",
        "edit_grades"
    ],

    "Administrator": [
        "view_courses",
        "view_grades",
        "edit_grades",
        "manage_users"
    ]
}

users_roles = {
    "Alice": "Student",
    "Bob": "Teacher",
    "Charlie": "Administrator"
}


def check_rbac_access(user, permission):
    if user not in users_roles:
        return False

    role = users_roles[user]

    return permission in roles.get(role, [])


# Tests
print("Can Alice edit grades?",
      check_rbac_access("Alice", "edit_grades"))

print("Can Bob view grades?",
      check_rbac_access("Bob", "view_grades"))

print("Can Charlie manage users?",
      check_rbac_access("Charlie", "manage_users"))

print("Can Alice submit assignment?",
      check_rbac_access("Alice", "submit_assignment"))

# Exercise 01 - Part C: MAC

security_levels = {
    "Public": 1,
    "Confidential": 2,
    "Restricted": 3
}

users_clearance = {
    "Alice": "Public",
    "Bob": "Confidential",
    "Charlie": "Restricted"
}

resources_labels = {
    "courses.txt": "Public",
    "grades.txt": "Confidential",
    "exam.txt": "Restricted"
}


def check_mac_access(user, resource):
    if user not in users_clearance:
        return False

    if resource not in resources_labels:
        return False

    user_level = security_levels[users_clearance[user]]
    resource_level = security_levels[resources_labels[resource]]

    return user_level >= resource_level


# Tests
print("Alice accessing courses:",
      check_mac_access("Alice", "courses.txt"))

print("Alice accessing exam:",
      check_mac_access("Alice", "exam.txt"))

print("Bob accessing grades:",
      check_mac_access("Bob", "grades.txt"))

print("Charlie accessing exam:",
      check_mac_access("Charlie", "exam.txt"))

# Exercise 01 - Part C: ABAC

from datetime import datetime, time

users_attributes = {
    "Alice": {
        "department": "Computer Science",
        "role": "Teacher"
    },

    "Bob": {
        "department": "Mathematics",
        "role": "Teacher"
    },

    "Charlie": {
        "department": "Computer Science",
        "role": "Student"
    }
}
def check_abac_access(user, access_time):
    if user not in users_attributes:
        return False

    attributes = users_attributes[user]

    allowed_start = time(8, 0)
    allowed_end = time(17, 0)

    return (
        attributes["department"] == "Computer Science"
        and attributes["role"] == "Teacher"
        and allowed_start <= access_time <= allowed_end
    )


# RBAC and ABAC comparison
def compare_access(user, access_time):
    rbac = check_rbac_access(user, "view_grades")
    abac = check_abac_access(user, access_time)

    print("\nUser:", user)
    print("RBAC decision:", rbac)
    print("ABAC decision:", abac)


compare_access("Bob", time(10, 0))
compare_access("Charlie", time(10, 0))
compare_access("Alice", time(18, 0))
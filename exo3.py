# Exercise 03: Identity and Access Management (IAM)

# Roles and permissions
roles = {
    "Student": [
        "view_courses",
        "submit_assignment"
    ],

    "Teacher": [
        "view_courses",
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

# Users database
users = {
    "U001": {
        "name": "Djinane",
        "role": "Student",
        "department": "Computer Science",
        "status": "Active"
    },

    "U002": {
        "name": "Manal",
        "role": "Teacher",
        "department": "Computer Science",
        "status": "Active"
    },

    "U003": {
        "name": "Alaa",
        "role": "Administrator",
        "department": "Administration",
        "status": "Active"
    },

    "U004": {
        "name": "Ichrak",
        "role": "Student",
        "department": "Mathematics",
        "status": "Active"
    }
}

# Audit log
audit_log = []


def log_operation(operation):
    audit_log.append(operation)


# 1. Create a user
def create_user():
    user_id = input("Enter user ID: ")

    if user_id in users:
        print("Error: User ID already exists.")
        return

    name = input("Enter user name: ")
    role = input("Enter role (Student/Teacher/Administrator): ")

    if role not in roles:
        print("Invalid role.")
        return

    department = input("Enter department: ")

    users[user_id] = {
        "name": name,
        "role": role,
        "department": department,
        "status": "Active"
    }

    log_operation(f"Created account: {user_id}")

    print("User created successfully.")


# 2. Assign or change a role
def change_role():
    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Unknown user.")
        return

    if users[user_id]["status"] != "Active":
        print("Cannot change the role of a deactivated account.")
        return

    new_role = input("Enter new role: ")

    if new_role not in roles:
        print("Invalid role.")
        return

    old_role = users[user_id]["role"]

    users[user_id]["role"] = new_role

    log_operation(
        f"Role changed for {user_id}: {old_role} -> {new_role}"
    )

    print("Role updated successfully.")


# 3. Display user permissions
def display_permissions():
    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Unknown user.")
        return

    user = users[user_id]

    print("\nName:", user["name"])
    print("Role:", user["role"])
    print("Status:", user["status"])

    if user["status"] != "Active":
        print("Access denied: Account is deactivated.")
        return

    print("Permissions:")

    for permission in roles[user["role"]]:
        print("-", permission)


# 4. Update user information
def update_user():
    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Unknown user.")
        return

    print("1. Update name")
    print("2. Update department")

    choice = input("Choose an option: ")

    if choice == "1":
        users[user_id]["name"] = input("New name: ")

    elif choice == "2":
        users[user_id]["department"] = input("New department: ")

    else:
        print("Invalid choice.")
        return

    log_operation(f"Updated information for {user_id}")

    print("Information updated successfully.")


# 5. Deactivate an account
def deactivate_account():
    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Unknown user.")
        return

    if users[user_id]["status"] == "Inactive":
        print("Account is already inactive.")
        return

    users[user_id]["status"] = "Inactive"

    log_operation(f"Deactivated account: {user_id}")

    print("Account deactivated successfully.")


# 6. Display audit log
def display_audit_log():
    print("\n===== AUDIT LOG =====")

    if not audit_log:
        print("No operations recorded.")
        return 
    
    for index, operation in enumerate(audit_log, start=1):
        print(index, "-", operation)


# Main menu
def main():

    while True:

        print("\n===== IAM MANAGEMENT SYSTEM =====")
        print("1. Create a user")
        print("2. Assign or change a role")
        print("3. Display user permissions")
        print("4. Update user information")
        print("5. Deactivate an account")
        print("6. Display audit log")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_user()

        elif choice == "2":
            change_role()

        elif choice == "3":
            display_permissions()

        elif choice == "4":
            update_user()

        elif choice == "5":
            deactivate_account()

        elif choice == "6":
            display_audit_log()

        elif choice == "0":
            print("Exiting IAM system...")
            break

        else:
            print("Invalid menu choice. Try again.")


# Run application
if __name__ == "__main__":
    main()
# Define user roles and permissions

ROLES = {
    "admin": ["read", "write", "delete"],
    "seller": ["read", "write"],
    "customer": ["read"]
}


def check_permission(role, action):

    # Check whether role exists
    if role not in ROLES:
        return False, "Invalid user role"

    # Check whether action is allowed
    if action not in ROLES[role]:
        return False, "Permission denied"

    return True, "Permission granted"


# Test the function

print(check_permission("admin", "delete"))

print(check_permission("seller", "write"))

print(check_permission("customer", "delete"))
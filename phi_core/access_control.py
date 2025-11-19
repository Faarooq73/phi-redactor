import getpass

ALLOWED_USERS = {
    "admin": ["root", "admin_user"],
    "auditor": ["compliance_user"],
    "standard": ["it_user"]
}

def require_role(required_role: str):
    user = getpass.getuser()

    if user not in ALLOWED_USERS.get(required_role, []):
        raise PermissionError(
            f"User '{user}' does not have '{required_role}' permissions."
        )

    return True

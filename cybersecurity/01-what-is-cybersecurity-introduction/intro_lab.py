"""Decide who can edit a class record."""

def may_edit_grades(role):
    permitted_roles = {'teacher'}
    return role in permitted_roles


if __name__ == "__main__":
    print(may_edit_grades('teacher'))

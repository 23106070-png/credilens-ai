from sqlalchemy import inspect

from backend.app.database.session import engine


def test_core_tables_exist():
    names = set(inspect(engine).get_table_names())
    expected = {"users", "roles", "permissions", "user_roles", "role_permissions", "audit_logs"}
    assert expected <= names

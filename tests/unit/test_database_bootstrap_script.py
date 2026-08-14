from pathlib import Path

SCRIPT = Path(__file__).parents[2] / "scripts" / "bootstrap_database_roles.sql"


def test_schema_owner_default_privileges_are_applied_as_schema_owner() -> None:
    sql = SCRIPT.read_text()

    grant_membership = sql.index("GRANT changeops_schema_owner TO CURRENT_USER;")
    set_role = sql.index("SET ROLE changeops_schema_owner;")
    alter_defaults = sql.index("ALTER DEFAULT PRIVILEGES IN SCHEMA public")
    reset_role = sql.index("RESET ROLE;")
    revoke_membership = sql.index("REVOKE changeops_schema_owner FROM CURRENT_USER;")

    assert grant_membership < set_role < alter_defaults < reset_role < revoke_membership
    assert sql.count("ALTER DEFAULT PRIVILEGES IN SCHEMA public") == 3


def test_privilege_bootstrap_is_atomic() -> None:
    sql = SCRIPT.read_text()

    assert sql.index("BEGIN;") < sql.index("GRANT changeops_schema_owner TO CURRENT_USER;")
    assert sql.index("REVOKE changeops_schema_owner FROM CURRENT_USER;") < sql.index("COMMIT;")

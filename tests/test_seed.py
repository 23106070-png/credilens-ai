from sqlalchemy import func, select

from backend.app.database.seed import PERMISSIONS, ROLES, seed
from backend.app.database.session import SessionLocal
from backend.app.models import Permission, Role


def test_seed_is_idempotent_and_complete():
    with SessionLocal() as db:
        seed(db)
        seed(db)  # a second run must not create duplicates
        assert db.scalar(select(func.count()).select_from(Role)) == len(ROLES)
        assert db.scalar(select(func.count()).select_from(Permission)) == len(PERMISSIONS)

        applicant = db.scalar(select(Role).where(Role.name == "applicant"))
        codes = {p.code for p in applicant.permissions}
        assert "loan:apply" in codes
        assert "user:manage" not in codes  # applicants must not manage users

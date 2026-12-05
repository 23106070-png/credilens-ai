from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.database.session import SessionLocal
from backend.app.models import Permission, Role

PERMISSIONS = {
    "loan:apply": "Submit a loan application",
    "loan:view_own": "View own loan applications",
    "loan:view_all": "View all loan applications",
    "loan:review": "Review and assess loan applications",
    "document:upload": "Upload documents",
    "document:view": "View documents",
    "risk:view": "View credit-risk predictions and explanations",
    "reconciliation:run": "Run loan reconciliation",
    "reconciliation:view": "View reconciliation results",
    "kyc:manage": "Manage KYC records",
    "collateral:manage": "Manage collateral records",
    "exception:view": "View exception cases",
    "exception:make": "Propose a resolution (maker)",
    "exception:approve": "Approve or reject a resolution (checker)",
    "report:view": "View operational reports",
    "user:manage": "Manage users and roles",
    "audit:view": "View audit logs",
}

ROLES = {
    "applicant": (
        "Loan applicant",
        ["loan:apply", "loan:view_own", "document:upload"],
    ),
    "loan_officer": (
        "Loan officer",
        ["loan:view_all", "loan:review", "document:view", "risk:view",
         "reconciliation:view", "exception:view", "exception:make",
         "exception:approve", "report:view"],
    ),
    "operations": (
        "Operations employee",
        ["document:upload", "document:view", "reconciliation:run",
         "reconciliation:view", "kyc:manage", "collateral:manage",
         "exception:view", "exception:make"],
    ),
    "admin": (
        "Administrator",
        ["user:manage", "audit:view", "report:view", "exception:view",
         "exception:approve", "reconciliation:view", "risk:view",
         "loan:view_all"],
    ),
}


def seed(db: Session) -> None:
    """Create missing roles and permissions. Safe to run repeatedly."""
    perms: dict[str, Permission] = {}
    for code, description in PERMISSIONS.items():
        perm = db.scalar(select(Permission).where(Permission.code == code))
        if perm is None:
            perm = Permission(code=code, description=description)
            db.add(perm)
        perms[code] = perm

    for name, (description, codes) in ROLES.items():
        role = db.scalar(select(Role).where(Role.name == name))
        if role is None:
            role = Role(name=name, description=description)
            db.add(role)
        role.permissions = [perms[c] for c in codes]

    db.commit()


if __name__ == "__main__":
    with SessionLocal() as session:
        seed(session)
    print(f"Seeded {len(ROLES)} roles and {len(PERMISSIONS)} permissions.")

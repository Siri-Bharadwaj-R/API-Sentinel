
from decimal import Decimal

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.database import Base
from app.models import User, BankAccount


def test_user_can_own_multiple_bank_accounts(tmp_path):
    database_file = tmp_path / "test_accounts.db"

    engine = create_engine(
        f"sqlite:///{database_file}"
    )

    Base.metadata.create_all(bind=engine)

    with Session(engine) as db:
        user = User(
            email="alice@securebank.test",
            password_hash="test-hash",
        )

        db.add(user)
        db.flush()

        account_one = BankAccount(
            account_number="SB100001",
            owner_id=user.id,
            account_type="savings",
        )

        account_two = BankAccount(
            account_number="SB100002",
            owner_id=user.id,
            account_type="current",
        )

        db.add_all([account_one, account_two])
        db.commit()

        db.refresh(user)

        assert len(user.accounts) == 2
        assert user.accounts[0].owner_id == user.id
        assert user.accounts[1].owner_id == user.id

    engine.dispose()


def test_bank_account_default_values(tmp_path):
    database_file = tmp_path / "test_defaults.db"

    engine = create_engine(
        f"sqlite:///{database_file}"
    )

    Base.metadata.create_all(bind=engine)

    with Session(engine) as db:
        user = User(
            email="bob@securebank.test",
            password_hash="test-hash",
        )

        db.add(user)
        db.flush()

        account = BankAccount(
            account_number="SB100003",
            owner_id=user.id,
            account_type="savings",
        )

        db.add(account)
        db.commit()
        db.refresh(account)

        assert account.balance == Decimal("0.00")
        assert account.currency == "INR"
        assert account.is_active is True

    engine.dispose()

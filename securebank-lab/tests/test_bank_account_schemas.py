from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas import BankAccountCreate, BankAccountResponse


def test_valid_savings_account_creation():
    account = BankAccountCreate(
        account_type="savings",
    )

    assert account.account_type == "savings"


def test_valid_current_account_creation():
    account = BankAccountCreate(
        account_type="current",
    )

    assert account.account_type == "current"


def test_invalid_account_type_is_rejected():
    with pytest.raises(ValidationError):
        BankAccountCreate(
            account_type="business",
        )


def test_bank_account_response_schema():
    account = BankAccountResponse(
        id=1,
        account_number="SB100001",
        account_type="savings",
        balance=Decimal("5000.00"),
        currency="INR",
        is_active=True,
    )

    assert account.id == 1
    assert account.balance == Decimal("5000.00")
    assert account.currency == "INR"
    assert account.is_active is True
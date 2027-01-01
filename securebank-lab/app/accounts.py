from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import BankAccount, User
from app.schemas import BankAccountCreate, BankAccountResponse


router = APIRouter(
    prefix="/accounts",
    tags=["Bank Accounts"],
)


@router.post(
    "/",
    response_model=BankAccountResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_bank_account(
    account_data: BankAccountCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    account_number = f"SB{current_user.id:04d}{len(current_user.accounts) + 1:04d}"

    new_account = BankAccount(
        account_number=account_number,
        owner_id=current_user.id,
        account_type=account_data.account_type,
    )

    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account


@router.get(
    "/",
    response_model=list[BankAccountResponse],
)
def get_my_accounts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    accounts = db.scalars(
        select(BankAccount).where(
            BankAccount.owner_id == current_user.id
        )
    ).all()

    return accounts
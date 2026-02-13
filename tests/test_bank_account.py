import pytest
from app.models import BankAccount


def test_deposit_increases_balance():
    acc = BankAccount(account_id=1, owner="Georges", _balance=0.0)

    acc.deposit(100)

    assert acc.balance == 100


def test_deposit_invalid_amount_raises_error():
    acc = BankAccount(account_id=1, owner="Georges", _balance=0.0)

    with pytest.raises(ValueError):
        acc.deposit(0)

    with pytest.raises(ValueError):
        acc.deposit(-10)


def test_withdraw_decreases_balance():
    acc = BankAccount(account_id=1, owner="Georges", _balance=100.0)

    acc.withdraw(40)

    assert acc.balance == 60


def test_withdraw_invalid_amount_raises_error():
    acc = BankAccount(account_id=1, owner="Georges", _balance=100.0)

    with pytest.raises(ValueError):
        acc.withdraw(0)

    with pytest.raises(ValueError):
        acc.withdraw(-5)


def test_withdraw_insufficient_funds_raises_error():
    acc = BankAccount(account_id=1, owner="Georges", _balance=50.0)

    with pytest.raises(ValueError):
        acc.withdraw(100)

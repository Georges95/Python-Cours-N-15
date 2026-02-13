import pytest
from app.bank import Bank


def test_create_account_adds_account():
    bank = Bank()
    acc = bank.create_account("Georges")

    assert acc.owner == "Georges"
    assert acc.balance == 0.0
    assert len(bank.accounts) == 1


def test_create_account_empty_owner_raises_error():
    bank = Bank()

    with pytest.raises(ValueError):
        bank.create_account("")


def test_transfer_moves_money_between_accounts():
    bank = Bank()

    acc1 = bank.create_account("Georges")
    acc2 = bank.create_account("Alice")

    acc1.deposit(100)

    bank.transfer(from_id=acc1.account_id, to_id=acc2.account_id, amount=40)

    assert acc1.balance == 60
    assert acc2.balance == 40


def test_transfer_invalid_amount_raises_error():
    bank = Bank()

    acc1 = bank.create_account("Georges")
    acc2 = bank.create_account("Alice")

    with pytest.raises(ValueError):
        bank.transfer(acc1.account_id, acc2.account_id, 0)

    with pytest.raises(ValueError):
        bank.transfer(acc1.account_id, acc2.account_id, -10)


def test_transfer_missing_accounts_raises_error():
    bank = Bank()

    acc1 = bank.create_account("Georges")
    acc1.deposit(50)

    with pytest.raises(ValueError):
        bank.transfer(acc1.account_id, 999, 10)

    with pytest.raises(ValueError):
        bank.transfer(999, acc1.account_id, 10)

from app.models import BankAccount


class Bank:
    def __init__(self) -> None:
        self._accounts: list[BankAccount] = []
        self._next_id = 1

    @property
    def accounts(self) -> list[BankAccount]:
        return self._accounts

    def create_account(self, owner: str) -> BankAccount:
        owner = owner.strip()
        if owner == "":
            raise ValueError("Nom du propriétaire vide.")

        acc = BankAccount(account_id=self._next_id, owner=owner, _balance=0.0)
        self._accounts.append(acc)
        self._next_id += 1
        return acc

    def find_account(self, account_id: int) -> BankAccount | None:
        for acc in self._accounts:
            if acc.account_id == account_id:
                return acc
        return None

    def transfer(self, from_id: int, to_id: int, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Montant invalide.")

        from_acc = self.find_account(from_id)
        to_acc = self.find_account(to_id)

        if from_acc is None:
            raise ValueError("Compte source introuvable.")
        if to_acc is None:
            raise ValueError("Compte destination introuvable.")

        # retrait puis dépôt
        from_acc.withdraw(amount)
        to_acc.deposit(amount)

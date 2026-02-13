from dataclasses import dataclass


@dataclass
class BankAccount:
    account_id: int
    owner: str
    _balance: float = 0.0

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Montant invalide. Dépôt impossible.")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Montant invalide. Retrait impossible.")
        if amount > self._balance:
            raise ValueError("Solde insuffisant.")
        self._balance -= amount

    def display(self) -> str:
        return (
            f"Compte #{self.account_id} - {self.owner} : "
            f"{self._balance:.2f} €"
        )

    def to_dict(self) -> dict:
        return {
            "account_id": self.account_id,
            "owner": self.owner,
            "balance": self._balance
        }

    @staticmethod
    def from_dict(data: dict) -> "BankAccount":
        account_id = int(data.get("account_id", 0))
        owner = str(data.get("owner", "")).strip()
        balance = float(data.get("balance", 0.0))
        return BankAccount(
            account_id=account_id,
            owner=owner,
            _balance=balance
        )

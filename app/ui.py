from app.models import BankAccount


def show_menu() -> None:
    print()
    print("=== MENU BANQUE ===")
    print("1 - Créer un compte")
    print("2 - Voir les comptes")
    print("3 - Déposer")
    print("4 - Retirer")
    print("5 - Transférer")
    print("6 - Quitter")


def show_accounts(accounts: list[BankAccount]) -> None:
    print()
    print("=== Comptes ===")

    if len(accounts) == 0:
        print("Aucun compte.")
        return

    for acc in accounts:
        print(acc.display())

from app.bank import Bank
from app.ui import show_menu, show_accounts
from app.utils import ask_int, ask_float


def main() -> None:
    bank = Bank()

    while True:
        show_menu()
        choice = input("Choix : ").strip()

        if choice == "1":
            owner = input("Nom du propriétaire : ").strip()
            try:
                acc = bank.create_account(owner)
                print("Compte créé ✅ :", acc.display())
            except ValueError as e:
                print("Erreur :", e)

        elif choice == "2":
            show_accounts(bank.accounts)

        elif choice == "3":
            acc_id = ask_int("ID du compte : ")
            amount = ask_float("Montant à déposer : ")

            acc = bank.find_account(acc_id)
            if acc is None:
                print("Compte introuvable.")
                continue

            try:
                acc.deposit(amount)
                print("Dépôt OK ✅")
                print(acc.display())
            except ValueError as e:
                print("Erreur :", e)

        elif choice == "4":
            acc_id = ask_int("ID du compte : ")
            amount = ask_float("Montant à retirer : ")

            acc = bank.find_account(acc_id)
            if acc is None:
                print("Compte introuvable.")
                continue

            try:
                acc.withdraw(amount)
                print("Retrait OK ✅")
                print(acc.display())
            except ValueError as e:
                print("Erreur :", e)

        elif choice == "5":
            from_id = ask_int("ID compte source : ")
            to_id = ask_int("ID compte destination : ")
            amount = ask_float("Montant à transférer : ")

            try:
                bank.transfer(from_id, to_id, amount)
                print("Transfert OK ✅")
            except ValueError as e:
                print("Erreur :", e)

        elif choice == "6":
            print("Au revoir 👋")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()

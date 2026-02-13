def ask_int(prompt: str) -> int:
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Erreur : entre un entier valide.")


def ask_float(prompt: str) -> float:
    while True:
        text = input(prompt).strip().replace(",", ".")
        try:
            return float(text)
        except ValueError:
            print("Erreur : entre un nombre valide.")

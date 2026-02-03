"""
Script che, dato un file JSON e un nome utente, trova l'id corrispondente
e restituisce il link al profilo CardTrader: https://www.cardtrader.com/users/{id}
"""

import argparse
import json
import sys

BASE_URL = "https://www.cardtrader.com/users/"


def load_users(json_path: str) -> list:
    """Carica la lista utenti dal file JSON."""
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Errore: file non trovato '{json_path}'", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Errore: JSON non valido - {e}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(data, list):
        print("Errore: il JSON deve contenere una lista di utenti", file=sys.stderr)
        sys.exit(1)
    return data


def find_user_id(users: list, username: str) -> str | None:
    """
    Cerca l'utente per nome (campo 'n') o per id (campo 'id'), case-insensitive.
    Restituisce l'id se trovato, altrimenti None.
    """
    username_lower = username.strip().lower()
    for user in users:
        if not isinstance(user, dict):
            continue
        # Cerca in 'n' (nome) e in 'id'
        for key in ("n", "id"):
            val = user.get(key)
            if val is not None and str(val).lower() == username_lower:
                uid = user.get("id")
                if uid is not None:
                    return str(uid)
    return None


def main():
    parser = argparse.ArgumentParser(
        description="Cerca un utente nel JSON e stampa il link al profilo CardTrader."
    )
    parser.add_argument(
        "json_file",
        help="Percorso del file JSON (es. users_CardTrader.json)",
    )
    parser.add_argument(
        "username",
        help="Nome utente o id da cercare",
    )
    args = parser.parse_args()

    users = load_users(args.json_file)
    user_id = find_user_id(users, args.username)

    if user_id is None:
        print(f"Utente non trovato: '{args.username}'", file=sys.stderr)
        sys.exit(1)

    link = BASE_URL + user_id
    print(link)
    return link


if __name__ == "__main__":
    main()

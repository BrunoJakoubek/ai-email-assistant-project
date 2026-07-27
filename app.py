"""Ulazna točka aplikacije."""

import os

from dotenv import load_dotenv


def process_request(user_request: str) -> str:
    """Obradi korisnički zahtjev.

    Ovdje se kasnije može dodati poziv AI modelu, bazi podataka
    ili vanjskom sustavu za podršku.
    """
    return f"Zaprimljen zahtjev: {user_request}"


def main() -> None:
    """Pokreni jednostavno sučelje u terminalu."""
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        print("Napomena: OPENAI_API_KEY nije postavljen u .env datoteci.")

    print("AI IT Support Assistant")
    print("Upiši 'izlaz' za završetak.\n")

    while True:
        user_request = input("Korisnik: ").strip()

        if user_request.lower() in {"izlaz", "exit", "quit"}:
            print("Doviđenja!")
            break

        if not user_request:
            continue

        print(f"Asistent: {process_request(user_request)}\n")


if __name__ == "__main__":
    main()

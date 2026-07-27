# AI Email Assistant Project

Općeniti početni kostur Python aplikacije za AI asistenta za e-poštu.
Trenutačna verzija ima jednostavno terminalno sučelje i mjesto za buduću
poslovnu logiku.

## Struktura

```text
ai-email-assistant-project/
├── venv/               # lokalno virtualno okruženje
├── app.py              # ulazna točka aplikacije
├── .env                # lokalne tajne (nije u Gitu)
├── .env.example        # primjer potrebnih postavki
├── .gitignore
├── requirements.txt
└── README.md
```

Kako projekt bude rastao, možeš dodati:

```text
├── database.db         # lokalna baza podataka
├── prompts.py          # AI upute i predlošci
├── utils.py            # pomoćne funkcije
├── services/           # integracije i poslovna logika
└── tests/              # automatski testovi
```

## Pokretanje

Aktiviraj virtualno okruženje:

```bash
source venv/bin/activate
```

Instaliraj ovisnosti:

```bash
python -m pip install -r requirements.txt
```

U datoteku `.env` upiši potrebne lokalne vrijednosti:

```dotenv
OPENAI_API_KEY=tvoj_api_kljuc
```

Pokreni aplikaciju:

```bash
python app.py
```

## Sljedeći korak

Funkcija `process_request()` u `app.py` namjerno je jednostavna. U nju se
kasnije može spojiti AI API, sustav za tikete, baza znanja ili web-sučelje.

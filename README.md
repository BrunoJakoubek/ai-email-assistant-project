# AI Email Assistant Project

Jednostavna Streamlit aplikacija za AI asistenta za e-poštu. Trenutačna
verzija omogućuje unos e-maila ili ticketa i priprema sučelje za buduću
analizu pomoću Google Gemini API-ja.

## Struktura

```text
ai-email-assistant-project/
├── venv/               # lokalno virtualno okruženje
├── app.py              # Streamlit aplikacija
├── .env                # lokalne tajne (nije u Gitu)
├── .env.example        # primjer potrebnih postavki
├── .gitignore
├── requirements.txt
└── README.md
```

Kako projekt bude rastao, mogu se dodati:

```text
├── database.db         # lokalna baza podataka
├── prompts.py          # Gemini upute i predlošci
├── utils.py            # pomoćne funkcije
├── services/           # Gemini integracija i poslovna logika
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
GEMINI_API_KEY=tvoj_gemini_api_kljuc
```

Pokreni aplikaciju:

```bash
streamlit run app.py
```

Streamlit će u terminalu prikazati lokalnu adresu aplikacije, u pravilu
`http://localhost:8501`.

## Trenutačno stanje

Aplikacija prikazuje obrazac i provjerava je li korisnik unio sadržaj. Poziv
prema Google Gemini API-ju još nije implementiran.

## Sigurnost

Datoteka `.env` nalazi se u `.gitignore` i ne smije se spremati u Git.
Datoteka `.env.example` sadrži samo naziv varijable, bez stvarnog API ključa.

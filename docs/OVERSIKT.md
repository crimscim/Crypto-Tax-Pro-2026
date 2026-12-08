# Crypto-Tax-Pro-2026 – oversikt

> **Status: tidlig prototype / plassholderkode.** Repoet inneholder ikke et fungerende produkt ennå.
> Denne filen er lagt til 2026-12-08 som standarddokumentasjon. Den beskriver hva som faktisk finnes i koden, ikke hva README-en lover.

> **Ikke finansiell rådgivning.** All data i koden er faste eksempler. Ingenting her er et investeringsgrunnlag, og ingen ekte handel utføres.

## Hva repoet er ment å bli

Crypto Tax & Reporting SaaS - Automated Tax Compliance for 2026

Se `README.md` for den opprinnelige produktbeskrivelsen. Funksjonene og prisene der er planer.

## Hva koden gjør i dag

`tax_engine.py` summerer felter kalt `gain` og ganger med 25 % for Norge og 20 % ellers, og returnerer et fast rapport-lenke-eksempel. `stripe_webhook.py` har en funksjon som svarer «success» på en betalingshendelse. `tax.py` skriver én linje. `STRIPE_SETUP.md` er en kort sjekkliste.

## Kjente mangler

- Skatteberegningen er en plassholder og følger ikke norske skatteregler. Ikke bruk den til ekte skattemelding.
- Webhook-funksjonen verifiserer ikke Stripe-signatur. Det må legges inn før noe settes i drift.
- `report_url` er et fast eksempel.
- Ingen testdekning av logikk (bare syntakssjekk, se under).

## Slik kjører du

```bash
python3 -m venv .venv && source .venv/bin/activate
python tax_engine.py
```

## Struktur

```
├── STRIPE_SETUP.md
├── stripe_webhook.py
├── tax.py
├── tax_engine.py
│
├── .github/workflows/ci.yml   (ny, standardfil)
├── docs/OVERSIKT.md   (ny, standardfil)
├── tests/test_smoke.py   (ny, standardfil)
├── .gitignore   (ny, standardfil)
└── LICENSE   (ny, standardfil)
```

## Tester og CI

Røyktesten sjekker bare at filene har gyldig syntaks. Den kjører ikke koden.

```bash
python -m pip install pytest
python -m pytest -q tests
```

GitHub Actions kjører det samme ved hver push og pull request (`.github/workflows/ci.yml`).

## Veikart

- [ ] Sette seg inn i gjeldende skatteregler og få dem gjennomgått av en fagperson
- [ ] Bygge beregning for kjøp og salg med tester
- [ ] Legge til signaturverifisering (Stripe-signatur) i webhook
- [ ] Legge til requirements.txt

## Lisens

MIT. Se `LICENSE`.

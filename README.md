# Mini Tools API

Flask API providing mathematical, conversion, text and validation operations.

## Install and run

```bash
python -m pip install -r requirements.txt
python run.py
```

Every API response uses the same envelope and keeps its appropriate HTTP status:

```json
{"resultat": 77.0, "erreur": null, "version": "1.1.0"}
```

```json
{"resultat": null, "erreur": "Invalid parameter", "version": "1.1.0"}
```

## Routes

| Method | Route | Parameters / behavior |
|---|---|---|
| GET | `/sante` | Health check |
| GET | `/math/factorielle` | `n`, non-negative integer |
| GET | `/math/est_premier` | `n`, integer |
| GET | `/math/pgcd` | `a`, `b`, integers; both cannot be zero |
| GET | `/conversion/celsius_fahrenheit` | `c`, temperature in Celsius |
| GET | `/conversion/km_miles` | `km`, non-negative distance |
| GET | `/conversion/euros_devise` | `montant`, `devise` (`USD`, `GBP`, `XOF`) |
| GET | `/texte/palindrome` | `mot` |
| GET | `/texte/voyelles` | `texte` |
| GET | `/texte/inverser` | `texte` |
| GET | `/validation/email_valide` | `email` |

Currency rates are fixed indicative values: 1 EUR = 1.08 USD, 0.84 GBP and
655.957 XOF. USD/GBP are rounded to two decimals and XOF to the unit.
Negative distances and amounts are rejected; negative temperatures are
accepted.

## Tests

```bash
python -m pytest
```

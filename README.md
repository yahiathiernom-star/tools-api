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
| GET | `/conversion/kg_livres` | `kg`, non-negative mass in kilograms |
| GET | `/texte/palindrome` | `mot` |
| GET | `/texte/voyelles` | `texte` |
| GET | `/texte/inverser` | `texte` |
| GET | `/texte/mots` | `phrase` |
| GET | `/validation/email_valide` | `email` |
| POST | `/lot` | JSON body with `operation` and `valeurs` |

Currency rates are fixed indicative values: 1 EUR = 1.08 USD, 0.84 GBP and
655.957 XOF. USD/GBP are rounded to two decimals and XOF to the unit. The
kilogram conversion uses 1 kg = 2.2046226218 lb and rounds to two decimals.
Negative distances, weights and amounts are rejected; negative temperatures
are accepted.

Missing or invalid parameters and unsupported currencies return HTTP 400.
Exchange rates are not updated from an external source.

## Text operations

Text endpoints are documented in [docs/texte.md](docs/texte.md). They return
their operation data inside the common `resultat`, `erreur`, and `version`
response envelope.

## Batch operations

`POST /lot` accepts `factorielle` (Math), `celsius_fahrenheit` (Conversion),
`inverser` (Text), or `email_valide` (Validation). Each input is processed
independently; invalid values carry an item-level error while other values
continue. Unknown operations and malformed request bodies return HTTP 400.

```http
POST /lot
Content-Type: application/json
```

```json
{"operation":"factorielle","valeurs":[3,5,-1]}
```

```json
{"resultat":[{"valeur":3,"resultat":6,"erreur":null},{"valeur":5,"resultat":120,"erreur":null},{"valeur":-1,"resultat":null,"erreur":"Invalid value for operation"}],"erreur":null,"version":"1.1.0"}
```

## Tests

```bash
python -m pytest
```

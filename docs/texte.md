# Routes Texte

Toutes les routes de texte utilisent la méthode `GET` et renvoient le format
commun de l’API :

```json
{"resultat":{"phrase":"bonjour le monde","nombre_mots":3},"erreur":null,"version":"1.1.0"}
```

En cas d’erreur, `resultat` vaut `null`, `erreur` contient le message et le
statut HTTP indique le type d’erreur (par exemple `400` pour un paramètre
manquant ou invalide).

## `GET /texte/mots`

Compte les mots d’une phrase. Le paramètre obligatoire `phrase` doit contenir
du texte non vide. Les espaces successifs sont traités comme un seul
séparateur.

Exemple :

```http
GET /texte/mots?phrase=bonjour%20le%20monde
```

Réponse `200` :

```json
{"resultat":{"phrase":"bonjour le monde","nombre_mots":3},"erreur":null,"version":"1.1.0"}
```

Si `phrase` est absent ou vide, la route renvoie HTTP `400` dans le même
format d’enveloppe.

## Autres routes Texte

| Route | Paramètre obligatoire | Donnée dans `resultat` |
|---|---|---|
| `GET /texte/palindrome` | `mot` | `mot`, `valide` |
| `GET /texte/voyelles` | `texte` | `texte`, `nombre_voyelles` |
| `GET /texte/inverser` | `texte` | `texte`, `inverse` |
| `GET /texte/mots` | `phrase` | `phrase`, `nombre_mots` |

Pour chaque route, le paramètre doit être non vide. Les paramètres manquants
ou invalides renvoient HTTP `400` avec l’enveloppe commune.

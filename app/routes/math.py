from flask import Blueprint, request

from app.erreurs import erreur_400
from app.responses import success_response

math_bp = Blueprint("math", __name__)


def calculer_factorielle(n):
    if n < 0:
        raise ValueError("The value must be non-negative")
    resultat = 1
    for i in range(2, n + 1):
        resultat *= i
    return resultat


@math_bp.get("/factorielle")
def factorielle():
    n = request.args.get("n")

    # Vérifier que le paramètre existe
    if n is None:
        return erreur_400("Le paramètre n est obligatoire")

    # Vérifier que n est un entier
    try:
        n = int(n)
    except ValueError:
        return erreur_400("Le paramètre n doit être un entier")

    # Une factorielle n'accepte pas les nombres négatifs
    if n < 0:
        return erreur_400("Le paramètre n doit être positif ou nul")

    # Calculer la factorielle
    return success_response(calculer_factorielle(n))


@math_bp.get("/est_premier")
def est_premier():
    n = request.args.get("n")

    if n is None:
        return erreur_400("Le paramètre n est obligatoire")

    try:
        n = int(n)
    except ValueError:
        return erreur_400("Le paramètre n doit être un entier")

    if n < 2:
        return success_response(False)

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return success_response(False)

    return success_response(True)


@math_bp.get("/pgcd")
def pgcd():
    a = request.args.get("a")
    b = request.args.get("b")

    if a is None or b is None:
        return erreur_400("Les paramètres a et b sont obligatoires")

    try:
        a = int(a)
        b = int(b)
    except ValueError:
        return erreur_400("Les paramètres a et b doivent être des entiers")

    if a == 0 and b == 0:
        return erreur_400("Le PGCD de 0 et 0 n'est pas défini")

    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return success_response(a)

import re

from flask import Blueprint, request

from app.erreurs import erreur_400
from app.responses import success_response

validation_bp = Blueprint("validation", __name__)

EMAIL_REGEX = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
TELEPHONE_FR_REGEX = re.compile(r"^(?:\+33|0)[1-9]\d{8}$")


def email_est_valide(email):
    return bool(EMAIL_REGEX.match(email))


@validation_bp.get("/email_valide")
def email_valide():
    email = request.args.get("email", "").strip()

    if not email:
        return erreur_400("Le paramètre 'email' est requis")

    return success_response({"email": email, "valide": email_est_valide(email)})


@validation_bp.get("/telephone_fr")
def telephone_fr():
    numero = request.args.get("numero", "").strip()

    if not numero:
        return erreur_400("Le paramètre 'numero' est requis")

    numero_nettoye = re.sub(r"[\s.-]", "", numero)

    return success_response({
        "numero": numero,
        "valide": bool(TELEPHONE_FR_REGEX.match(numero_nettoye)),
    })
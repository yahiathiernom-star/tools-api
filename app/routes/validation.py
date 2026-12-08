import re

from flask import Blueprint, request

from app.erreurs import erreur_400
from app.responses import success_response

validation_bp = Blueprint("validation", __name__)

EMAIL_REGEX = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")


def email_est_valide(email):
    return bool(EMAIL_REGEX.match(email))


@validation_bp.get("/email_valide")
def email_valide():
    email = request.args.get("email", "").strip()

    if not email:
        return erreur_400("Le paramètre 'email' est requis")

    return success_response({"email": email, "valide": email_est_valide(email)})

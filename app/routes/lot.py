from decimal import Decimal, InvalidOperation
from typing import Any

from flask import Blueprint, request
from pydantic import BaseModel, ConfigDict, ValidationError

from app.responses import error_response, success_response
from app.routes.conversion import convertir_celsius_fahrenheit
from app.routes.math import calculer_factorielle
from app.routes.texte import inverser
from app.routes.validation import email_est_valide

lot_bp = Blueprint("lot", __name__)


class RequeteLot(BaseModel):
    model_config = ConfigDict(extra="forbid")

    operation: str
    valeurs: list[Any]


def _executer(operation, valeur):
    if operation == "factorielle":
        if isinstance(valeur, bool):
            raise ValueError("Value must be an integer")
        entier = int(valeur)
        if str(entier) != str(valeur).strip():
            raise ValueError("Value must be an integer")
        return calculer_factorielle(entier)
    if operation == "celsius_fahrenheit":
        if isinstance(valeur, bool):
            raise ValueError("Value must be numeric")
        nombre = Decimal(str(valeur))
        if not nombre.is_finite():
            raise ValueError("Value must be finite")
        return float(convertir_celsius_fahrenheit(nombre))
    if operation == "inverser":
        if not isinstance(valeur, str):
            raise ValueError("Value must be text")
        return inverser(valeur)
    if operation == "email_valide":
        if not isinstance(valeur, str) or not valeur.strip():
            raise ValueError("Value must be a non-empty email string")
        return {"email": valeur.strip(), "valide": email_est_valide(valeur.strip())}
    raise ValueError("Unknown operation")


@lot_bp.post("/lot")
def executer_lot():
    try:
        donnees = RequeteLot.model_validate(request.get_json(silent=True))
    except ValidationError:
        return error_response("Request body must contain an operation and a list of values", 400)
    except Exception:
        return error_response("Request body must be valid JSON", 400)

    operations = {"factorielle", "celsius_fahrenheit", "inverser", "email_valide"}
    if donnees.operation not in operations:
        return error_response("Unknown operation", 400)

    resultats = []
    for valeur in donnees.valeurs:
        try:
            resultats.append({"valeur": valeur, "resultat": _executer(donnees.operation, valeur), "erreur": None})
        except (ValueError, TypeError, InvalidOperation, OverflowError):
            resultats.append({"valeur": valeur, "resultat": None, "erreur": "Invalid value for operation"})
    return success_response(resultats)

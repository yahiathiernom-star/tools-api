from app.responses import error_response


def erreur_400(message="Paramètres invalides"):
    return error_response(message, 400)

from flask import Flask
from werkzeug.exceptions import HTTPException

from app.routes.conversion import conversion_bp
from app.routes.lot import lot_bp
from app.routes.math import math_bp
from app.routes.texte import texte_bp
from app.routes.validation import validation_bp
from app.responses import error_response, success_response


def create_app():
    app = Flask(__name__)

    # Enregistrement des modules
    app.register_blueprint(math_bp, url_prefix="/math")
    app.register_blueprint(conversion_bp, url_prefix="/conversion")
    app.register_blueprint(texte_bp, url_prefix="/texte")
    app.register_blueprint(validation_bp, url_prefix="/validation")
    app.register_blueprint(lot_bp)

    # Route commune : état de l'API
    @app.get("/sante")
    def sante():
        return success_response({"status": "ok"})

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        return error_response(error.description, error.code or 500)

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        app.logger.exception("Unhandled application exception")
        return error_response("Internal server error", 500)

    return app

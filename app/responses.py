from flask import jsonify

API_VERSION = "1.1.0"


def success_response(resultat, status=200):
    return jsonify({"resultat": resultat, "erreur": None, "version": API_VERSION}), status


def error_response(message, status=400):
    return jsonify({"resultat": None, "erreur": message, "version": API_VERSION}), status

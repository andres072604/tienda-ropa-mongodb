import hmac
from flask import current_app, jsonify, request


def requerir_token():
    esperado = current_app.config.get("API_TOKEN", "")
    if not esperado:
        return jsonify(error="La variable API_TOKEN no está configurada"), 503
    esquema, _, token = request.headers.get("Authorization", "").partition(" ")
    if esquema.lower() != "bearer" or not token or not hmac.compare_digest(token, esperado):
        return jsonify(error="Se requiere un Bearer Token válido"), 401
    return None

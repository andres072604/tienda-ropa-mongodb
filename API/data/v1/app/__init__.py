import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask.json.provider import DefaultJSONProvider
from bson import ObjectId
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from .controllers.recursos import crear_blueprint_recursos
from .controllers.reportes import reportes_bp
from .middleware import requerir_token


class MongoJSONProvider(DefaultJSONProvider):
    @staticmethod
    def default(value):
        if isinstance(value, ObjectId):
            return str(value)
        return DefaultJSONProvider.default(value)


def create_app():
    load_dotenv()
    app = Flask(__name__)
    app.json = MongoJSONProvider(app)
    app.config["MONGO_URI"] = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017/")
    app.config["MONGO_DB"] = os.getenv("MONGO_DB", "tienda_ropa_db")
    app.config["API_TOKEN"] = os.getenv("API_TOKEN", "")
    client = MongoClient(app.config["MONGO_URI"], serverSelectionTimeoutMS=5000)
    app.extensions["mongo_client"] = client
    app.extensions["mongo_db"] = client[app.config["MONGO_DB"]]

    # El front-end se sirve por separado (por ejemplo, desde localhost:5500).
    # Permite las peticiones Ajax desde ese servidor y sus preflight OPTIONS.
    @app.after_request
    def habilitar_cors(respuesta):
        origen = request.headers.get("Origin", "")
        if origen.startswith(("http://localhost:", "http://127.0.0.1:")):
            respuesta.headers["Access-Control-Allow-Origin"] = origen
            respuesta.headers["Vary"] = "Origin"
            respuesta.headers["Access-Control-Allow-Headers"] = "Authorization, Content-Type"
            respuesta.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        return respuesta

    @app.before_request
    def responder_preflight():
        if request.method == "OPTIONS":
            return "", 204

    # Se protege toda la API, incluidos los endpoints de reportes.
    app.before_request(requerir_token)
    for coleccion in ("usuarios", "marca", "prendas", "ventas"):
        app.register_blueprint(crear_blueprint_recursos(coleccion), url_prefix=f"/api/v1/{coleccion}")
    app.register_blueprint(reportes_bp, url_prefix="/api/v1/reportes")

    @app.errorhandler(PyMongoError)
    def error_mongo(error):
        app.logger.exception("Error de MongoDB")
        return jsonify(error="Error al comunicarse con MongoDB"), 503

    @app.errorhandler(404)
    def no_encontrado(_error):
        return jsonify(error="Ruta no encontrada"), 404

    @app.errorhandler(405)
    def metodo_no_permitido(_error):
        return jsonify(error="Método HTTP no permitido"), 405

    return app

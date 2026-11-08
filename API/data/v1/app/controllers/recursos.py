from flask import Blueprint, jsonify, request
from ..models.usuarios import ModeloUsuarios
from ..models.marca import ModeloMarca
from ..models.prendas import ModeloPrendas
from ..models.ventas import ModeloVentas

MODELOS = {
    "usuarios": ModeloUsuarios,
    "marca": ModeloMarca,
    "prendas": ModeloPrendas,
    "ventas": ModeloVentas,
}


def crear_blueprint_recursos(nombre):
    bp = Blueprint(f"{nombre}_bp", __name__)
    crear_modelo = MODELOS[nombre]

    @bp.get("")
    def listar():
        return jsonify(crear_modelo().listar()), 200

    @bp.get("/<identificador>")
    def obtener(identificador):
        documento = crear_modelo().obtener(identificador)
        if documento is None:
            return jsonify(error=f"No se encontró el registro en {nombre}"), 404
        return jsonify(documento), 200

    @bp.post("")
    def crear():
        datos = request.get_json(silent=True)
        if not isinstance(datos, dict) or not datos:
            return jsonify(error="El cuerpo debe ser un objeto JSON con los campos del registro"), 400
        documento = crear_modelo().crear(datos)
        return jsonify(documento), 201

    @bp.put("/<identificador>")
    def actualizar(identificador):
        datos = request.get_json(silent=True)
        if not isinstance(datos, dict) or not datos:
            return jsonify(error="El cuerpo debe ser un objeto JSON con los campos a actualizar"), 400
        documento = crear_modelo().actualizar(identificador, datos)
        if documento is None:
            return jsonify(error=f"No se encontró el registro en {nombre}"), 404
        return jsonify(documento), 200

    @bp.delete("/<identificador>")
    def eliminar(identificador):
        if not crear_modelo().eliminar(identificador):
            return jsonify(error=f"No se encontró el registro en {nombre}"), 404
        return "", 204

    return bp

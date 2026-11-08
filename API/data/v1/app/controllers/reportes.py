from flask import Blueprint, jsonify
from ..services.reportes import marcas_con_ventas, prendas_vendidas_stock, marcas_mas_vendidas

reportes_bp = Blueprint("reportes_bp", __name__)


@reportes_bp.get("/marcas-con-ventas")
def obtener_marcas_con_ventas():
    return jsonify(marcas_con_ventas()), 200


@reportes_bp.get("/prendas-vendidas-stock")
def obtener_prendas_vendidas_stock():
    return jsonify(prendas_vendidas_stock()), 200


@reportes_bp.get("/top-marcas")
def obtener_top_marcas():
    return jsonify(marcas_mas_vendidas()), 200

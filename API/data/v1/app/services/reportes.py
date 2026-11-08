from flask import current_app


def marcas_con_ventas():
    db = current_app.extensions["mongo_db"]
    pipeline = [
        {"$lookup": {"from": "prendas", "localField": "id_prenda", "foreignField": "_id", "as": "prenda"}},
        {"$unwind": "$prenda"},
        {"$lookup": {"from": "marca", "localField": "prenda.id_marca", "foreignField": "_id", "as": "marca"}},
        {"$unwind": "$marca"},
        {"$group": {"_id": "$marca._id", "nombre": {"$first": "$marca.nombre"}, "pais": {"$first": "$marca.pais"}}},
        {"$project": {"_id": 1, "nombre": 1, "pais": 1}},
        {"$sort": {"nombre": 1}},
    ]
    return list(db.ventas.aggregate(pipeline))


def prendas_vendidas_stock():
    db = current_app.extensions["mongo_db"]
    pipeline = [
        {"$group": {"_id": "$id_prenda", "cantidad_vendida": {"$sum": "$cantidad"}}},
        {"$lookup": {"from": "prendas", "localField": "_id", "foreignField": "_id", "as": "prenda"}},
        {"$unwind": "$prenda"},
        {"$project": {"_id": 0, "id_prenda": "$_id", "prenda": "$prenda.nombre", "cantidad_vendida": 1, "stock_restante": "$prenda.stock"}},
        {"$sort": {"prenda": 1}},
    ]
    return list(db.ventas.aggregate(pipeline))


def marcas_mas_vendidas():
    db = current_app.extensions["mongo_db"]
    pipeline = [
        {"$lookup": {"from": "prendas", "localField": "id_prenda", "foreignField": "_id", "as": "prenda"}},
        {"$unwind": "$prenda"},
        {"$group": {"_id": "$prenda.id_marca", "cantidad_ventas": {"$sum": 1}}},
        {"$lookup": {"from": "marca", "localField": "_id", "foreignField": "_id", "as": "marca"}},
        {"$unwind": "$marca"},
        {"$project": {"_id": 0, "id_marca": "$_id", "marca": "$marca.nombre", "cantidad_ventas": 1}},
        {"$sort": {"cantidad_ventas": -1, "marca": 1}},
        {"$limit": 5},
    ]
    return list(db.ventas.aggregate(pipeline))

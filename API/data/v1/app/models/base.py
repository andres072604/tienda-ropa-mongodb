from bson import ObjectId
from bson.errors import InvalidId
from flask import current_app


class ModeloColeccion:
    def __init__(self, nombre):
        self.coleccion = current_app.extensions["mongo_db"][nombre]

    @staticmethod
    def filtro_id(valor):
        # El proyecto anterior usa IDs numéricos en marca, prendas y ventas;
        # usuarios usa el ObjectId que MongoDB genera automáticamente.
        if valor.isdigit():
            return int(valor)
        try:
            return ObjectId(valor)
        except (InvalidId, TypeError):
            return valor

    def listar(self):
        return list(self.coleccion.find())

    def obtener(self, identificador):
        return self.coleccion.find_one({"_id": self.filtro_id(identificador)})

    def crear(self, datos):
        resultado = self.coleccion.insert_one(datos)
        return self.obtener(str(resultado.inserted_id))

    def actualizar(self, identificador, datos):
        datos.pop("_id", None)
        resultado = self.coleccion.update_one(
            {"_id": self.filtro_id(identificador)}, {"$set": datos}
        )
        return self.obtener(identificador) if resultado.matched_count else None

    def eliminar(self, identificador):
        resultado = self.coleccion.delete_one({"_id": self.filtro_id(identificador)})
        return resultado.deleted_count == 1

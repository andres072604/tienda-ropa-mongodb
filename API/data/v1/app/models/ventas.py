from .base import ModeloColeccion


class ModeloVentas(ModeloColeccion):
    def __init__(self):
        super().__init__("ventas")

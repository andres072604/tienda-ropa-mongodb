from .base import ModeloColeccion


class ModeloMarca(ModeloColeccion):
    def __init__(self):
        super().__init__("marca")

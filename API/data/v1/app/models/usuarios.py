from .base import ModeloColeccion


class ModeloUsuarios(ModeloColeccion):
    def __init__(self):
        super().__init__("usuarios")

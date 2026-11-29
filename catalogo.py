from errores import MaterialNoEncontradoError


class Catalogo:
    def __init__(self):
        self._materiales = {}

    def agregar(self, material):
        self._materiales[material.isbn] = material

    def buscar(self, isbn):
        try:
            return self._materiales[isbn]
        except KeyError as error:
            raise MaterialNoEncontradoError(isbn) from error
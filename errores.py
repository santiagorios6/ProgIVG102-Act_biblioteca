class BibliotecaError(Exception):
    """Base de todos los errores de la biblioteca."""


class MaterialNoEncontradoError(BibliotecaError):
    def __init__(self, isbn):
        super().__init__(f"ISBN {isbn} no esta en el catalogo")
        self.isbn = isbn


class SinEjemplaresError(BibliotecaError):
    def __init__(self, titulo):
        super().__init__(f"No hay ejemplares disponibles de {titulo}")
        self.titulo = titulo


class LimitePrestamosError(BibliotecaError):
    def __init__(self, usuario, limite):
        super().__init__(f"{usuario.nombre} alcanzo su limite de {limite}")
        self.usuario = usuario
        self.limite = limite


class PrestamoYaDevueltoError(BibliotecaError):
    def __init__(self, prestamo):
        super().__init__(f"El prestamo de {prestamo.material.titulo} ya fue devuelto")
        self.prestamo = prestamo
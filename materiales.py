from abc import ABC, abstractmethod
from errores import SinEjemplaresError


class Material(ABC):
    def __init__(self, titulo, autor, isbn, ejemplares_totales, **detalles):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.ejemplares_totales = ejemplares_totales
        self._ejemplares_disponibles = ejemplares_totales
        self.detalles = detalles

    @property
    def disponibles(self):
        return self._ejemplares_disponibles

    @disponibles.setter
    def disponibles(self, valor):
        if valor < 0 or valor > self.ejemplares_totales:
            raise ValueError(f"Disponibles debe estar entre 0 y {self.ejemplares_totales}")
        self._ejemplares_disponibles = valor

    def esta_disponible(self):
        return self.disponibles > 0

    def prestar(self):
        if not self.esta_disponible():
            raise SinEjemplaresError(self.titulo)
        self.disponibles -= 1
        return True

    def devolver(self):
        if self.disponibles >= self.ejemplares_totales:
            raise ValueError("Todos los ejemplares estan disponibles.")
        self.disponibles += 1

    @abstractmethod
    def dias_prestamo(self):
        pass

    def __str__(self):
        return f"{self.titulo} - {self.autor}"


class LibroFisico(Material):
    def __init__(self, titulo, autor, isbn, ejemplares_totales, ubicacion="Sin asignar", **detalles):
        super().__init__(titulo, autor, isbn, ejemplares_totales, **detalles)
        self.ubicacion = ubicacion

    def dias_prestamo(self):
        return 14


class RecursoDigital(Material):
    def __init__(self, titulo, autor, isbn, ejemplares_totales, formato="PDF", **detalles):
        super().__init__(titulo, autor, isbn, ejemplares_totales, **detalles)
        self.formato = formato

    def dias_prestamo(self):
        return 7


class LibroHibrido(LibroFisico, RecursoDigital):
    def __init__(self, titulo, autor, isbn, ejemplares_totales, ubicacion="Sin asignar", formato="PDF", **detalles):
        LibroFisico.__init__(self, titulo, autor, isbn, ejemplares_totales, ubicacion, **detalles)
        self.formato = formato

    def dias_prestamo(self):
        return min(LibroFisico.dias_prestamo(self), RecursoDigital.dias_prestamo(self))
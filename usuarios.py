from abc import ABC, abstractmethod


class Usuario(ABC):
    def __init__(self, nombre, codigo_estudiantil):
        self.nombre = nombre
        self.codigo_estudiantil = codigo_estudiantil

    @property
    def tipo(self):
        return type(self).__name__.lower()

    @abstractmethod
    def limite_prestamos(self):
        pass

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"


class Estudiante(Usuario):
    def limite_prestamos(self):
        return 3


class Docente(Usuario):
    def limite_prestamos(self):
        return 5


class Externo(Usuario):
    def limite_prestamos(self):
        return 1


class Investigador(Usuario):
    def limite_prestamos(self):
        return 10
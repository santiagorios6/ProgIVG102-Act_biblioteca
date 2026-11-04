from datetime import date, timedelta
from abc import ABC, abstractmethod


class Persona(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_nombre(self):
        print("Nombre:", self.nombre)


class Activo:
    def __init__(self, activo):
        self.activo = activo

    def verificar_activo(self):
        if not self.activo:
            raise ValueError(f"{self.nombre} no esta activo")


class Identificable:
    @staticmethod
    def es_codigo_valido(codigo):
        return codigo.isdigit() and len(codigo) == 10


class Bibliotecario(Persona, Activo):
    def __init__(self, nombre_empleado, num_empleado, empleado_activo):
        Persona.__init__(self, nombre_empleado)
        Activo.__init__(self, empleado_activo)
        self.num_empl = num_empleado

    def prestar_libro(self, libro, usuario):
        self.verificar_activo()
        libro.prestar()
        usuario.recibir_prestamo(libro)
        print(
            f"{self.nombre} ha entregado {libro.titulo} "
            f"a {usuario.nombre} en prestamo."
        )

    def reintegro_libro(self, libro, usuario):
        self.verificar_activo()
        libro.devolver()
        usuario.devolver_libro(libro)
        print(
            f"{self.nombre} ha recibido el libro "
            f"{libro.titulo} de {usuario.nombre}."
        )


class Usuario(Persona, Identificable, Activo):
    def __init__(
        self,
        nombre,
        pertenece_universidad,
        es_activo,
        carnet,
        tiene_devoluciones_pendientes=False,
        tipo_usuario="estudiante",
    ):
        Persona.__init__(self, nombre)
        Activo.__init__(self, es_activo)

        self.pertenece_universidad = pertenece_universidad
        self.carnet = carnet
        self.tiene_devoluciones_pendientes = tiene_devoluciones_pendientes
        self.tipo_usuario = tipo_usuario

    def recibir_prestamo(self, libro):
        print(f"{self.nombre} ha recibido el libro {libro.titulo} en prestamo.")

    def devolver_libro(self, libro):
        print(f"{self.nombre} ha devuelto el libro {libro.titulo}.")

    def pagar_multa(self, monto):
        print(f"{self.nombre} ha pagado una multa de {monto}.")

    def entregar_carnet(self):
        print("Carnet entregado.")

    def __str__(self):
        return f"{self.nombre} - {self.tipo_usuario}"

    def __repr__(self):
        return f"usuario(nombre={self.nombre!r}, carnet={self.carnet!r})"


class Libro(ABC):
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
            raise ValueError(
                f"Disponibles debe estar entre 0 y {self.ejemplares_totales}"
            )
        self._ejemplares_disponibles = valor

    def esta_disponible(self):
        return self.disponibles > 0

    def prestar(self):
        if not self.esta_disponible():
            raise ValueError(f"No hay ejemplares disponibles de '{self.titulo}'")
        self.disponibles -= 1
        return True

    def devolver(self):
        if self.disponibles >= self.ejemplares_totales:
            raise ValueError("Todos los ejemplares estan disponibles.")
        self.disponibles += 1

    @abstractmethod
    def dias_prestamo(self):
        """Cantidad de dias que puede prestarse este material."""
        pass

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    def __repr__(self):
        return (
            f"{type(self).__name__}(titulo={self.titulo!r}, "
            f"autor={self.autor!r}, isbn={self.isbn!r}, "
            f"ejemplares_totales={self.ejemplares_totales!r})"
        )


###################################################
class LibroFisico(Libro):
    def __init__(
        self,
        titulo,
        autor,
        isbn,
        ejemplares_totales,
        ubicacion="Sin asignar",
        **detalles,
    ):
        super().__init__(titulo, autor, isbn, ejemplares_totales, **detalles)
        self.ubicacion = ubicacion

    def dias_prestamo(self):
        return 14

    def __str__(self):
        return super().__str__() + f" (Fisico en {self.ubicacion})"

    def __repr__(self):
        return super().__repr__() + f", ubicacion={self.ubicacion!r})"


class RecursoDigital(Libro):
    def __init__(
        self,
        titulo,
        autor,
        isbn,
        ejemplares_totales,
        formato="PDF",
        **detalles,
    ):
        super().__init__(titulo, autor, isbn, ejemplares_totales, **detalles)
        self.formato = formato

    def dias_prestamo(self):
        return 7

    def __str__(self):
        return super().__str__() + f" (Digital en formato {self.formato})"

    def __repr__(self):
        return super().__repr__() + f", formato={self.formato!r})"


class LibroHibrido(LibroFisico, RecursoDigital):
    def __init__(
        self,
        titulo,
        autor,
        isbn,
        ejemplares_totales,
        ubicacion="Sin asignar",
        formato="PDF",
        **detalles,
    ):
        LibroFisico.__init__(self, titulo, autor, isbn, ejemplares_totales, ubicacion, **detalles)
        self.formato = formato

    def dias_prestamo(self):
        return min(LibroFisico.dias_prestamo(self), RecursoDigital.dias_prestamo(self))

    def __str__(self):
        return (
            f"{self.titulo} - {self.autor} "
            f"(Hibrido en {self.ubicacion}, formato {self.formato})"
        )

    def __repr__(self):
        return (
            f"{type(self).__name__}(titulo={self.titulo!r}, "
            f"autor={self.autor!r}, isbn={self.isbn!r}, "
            f"ejemplares_totales={self.ejemplares_totales!r}, "
            f"ubicacion={self.ubicacion!r}, formato={self.formato!r})"
        )


class Prestamo:
    def __init__(self, libro, estudiante, bibliotecario, fecha_prestamo, fecha_devolucion):
        self.libro = libro
        self.estudiante = estudiante
        self.bibliotecario = bibliotecario
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion
        self.estado = "Activo"

    @property
    def fecha_devolucion_esperada(self):
        return self.fecha_devolucion

    @classmethod
    def registrar_hoy(cls, libro, estudiante, bibliotecario=None, dias_prestamo=None):
        hoy = date.today()
        if dias_prestamo is None:
            dias_prestamo = libro.dias_prestamo()
        fecha_devolucion = hoy + timedelta(days=dias_prestamo)

        if bibliotecario is None:
            bibliotecario = Bibliotecario("Sistema", "N/A", True)

        return cls(libro, estudiante, bibliotecario, hoy, fecha_devolucion)

    def __str__(self):
        return (
            f"Prestamo de {self.libro.titulo} a {self.estudiante.nombre} "
            f"por {self.bibliotecario.nombre}"
        )

    def __repr__(self):
        return (
            f"Prestamo(libro={self.libro!r}, "
            f"estudiante={self.estudiante!r}, "
            f"bibliotecario={self.bibliotecario!r}, "
            f"fecha_devolucion={self.fecha_devolucion!r})"
        )


class ComprobantePrestamo:
    __slots__ = (
        "_libro_titulo",
        "_usuario_nombre",
        "_fecha_prestamo",
        "_fecha_devolucion",
    )

    def __init__(self, prestamo):
        self._libro_titulo = prestamo.libro.titulo
        self._usuario_nombre = prestamo.estudiante.nombre
        self._fecha_prestamo = prestamo.fecha_prestamo
        self._fecha_devolucion = prestamo.fecha_devolucion

    @property
    def libro_titulo(self):
        return self._libro_titulo

    @property
    def usuario_nombre(self):
        return self._usuario_nombre

    @property
    def fecha_prestamo(self):
        return self._fecha_prestamo

    @property
    def fecha_devolucion(self):
        return self._fecha_devolucion


Comprobanteprestamo = ComprobantePrestamo


if __name__ == "__main__":
    print("--- PRUEBAS DE LA PRÁCTICA 3 ---")

    bibliotecario = Bibliotecario("Ana Gómez", "E-1001", True)
    fisico = LibroFisico(
        "Clean Code",
        "Robert C. Martin",
        "978-0132350884",
        2,
        ubicacion="B-12",
    )
    digital = RecursoDigital(
        "Fluent Python",
        "Luciano Ramalho",
        "978-1492056355",
        5,
        formato="EPUB",
    )
    hibrido = LibroHibrido(
        "Python 3 OOP",
        "Dusty Phillips",
        "978-1789615852",
        3,
        ubicacion="C-03",
        formato="PDF",
    )

    catalogo = [fisico, digital, hibrido]
    u1 = Usuario("Camila Ruiz", True, True, "1093812345")

    print("\n1. Prueba de polimorfismo en dias_prestamo():")
    ultimo_prestamo = None
    for material in catalogo:
        material.prestar()
        ultimo_prestamo = Prestamo.registrar_hoy(material, u1, bibliotecario)
        print(
            f"{material.titulo} -> {material.dias_prestamo()} días. "
            f"Fecha límite: {ultimo_prestamo.fecha_devolucion_esperada}"
        )

    print("\n2. Prueba de __str__ y __repr__:")
    print(f"str(fisico): {str(fisico)}")
    print(f"repr(digital): {repr(digital)}")

    print("\n3. Prueba de MRO en LibroHibrido:")
    print([c.__name__ for c in LibroHibrido.__mro__])

    print("\n4. Prueba de ComprobantePrestamo:")
    comp = Comprobanteprestamo(ultimo_prestamo)
    print(
        f"Comprobante -> Libro: {comp.libro_titulo}, "
        f"Usuario: {comp.usuario_nombre}, Fecha: {comp.fecha_devolucion}"
    )

    print("\n5. Prueba de que Material es abstracta (debe dar TypeError):")
    try:
        Libro("Cualquiera", "Alguien", "123", 1)
    except TypeError as e:
        print(f"Error esperado: {e}")
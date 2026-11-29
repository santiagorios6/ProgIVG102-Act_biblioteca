from abc import ABC, abstractmethod
from datetime import date, timedelta
from typing import Protocol, runtime_checkable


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
      
        pass

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    def __repr__(self):
        return (
            f"{type(self).__name__}(titulo={self.titulo!r}, "
            f"autor={self.autor!r}, isbn={self.isbn!r}, "
            f"ejemplares_totales={self.ejemplares_totales!r})"
        )


class LibroFisico(Material):
    def __init__(
        self, titulo, autor, isbn, ejemplares_totales, ubicacion="Sin asignar", **detalles
    ):
        super().__init__(titulo, autor, isbn, ejemplares_totales, **detalles)
        self.ubicacion = ubicacion

    def dias_prestamo(self):
        return 14

    def __str__(self):
        return super().__str__() + f" (Fisico en {self.ubicacion})"

    def __repr__(self):
        return super().__repr__() + f", ubicacion={self.ubicacion!r})"


class RecursoDigital(Material):
    def __init__(
        self, titulo, autor, isbn, ejemplares_totales, formato="PDF", **detalles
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
        self, titulo, autor, isbn, ejemplares_totales, ubicacion="Sin asignar", formato="PDF", **detalles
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

    @abstractmethod
    def multa_por_dia(self):
        
        pass

    def calcular_multa(self, dias_retraso):
        return max(0, dias_retraso) * self.multa_por_dia()

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"


class Estudiante(Usuario):
    def limite_prestamos(self):
        return 3

    def multa_por_dia(self):
        return 500


class Docente(Usuario):
    def limite_prestamos(self):
        return 5

    def multa_por_dia(self):
        return 300


class Externo(Usuario):
    def limite_prestamos(self):
        return 1

    def multa_por_dia(self):
        return 1000

class Investigador(Usuario):
    def limite_prestamos(self):
        return 10

    def multa_por_dia(self):
        return 0


class Notificador(ABC):
   
    
    @abstractmethod
    def enviar(self, destinatario, mensaje):
       
        pass


class NotificadorConsola(Notificador):
    def enviar(self, destinatario, mensaje):
        print(f"[consola] Para {destinatario}: {mensaje}")


class NotificadorCorreo(Notificador):
    def __init__(self):
        self.bandeja_salida = []

    def enviar(self, destinatario, mensaje):
        self.bandeja_salida.append((destinatario, mensaje))



class Prestamo:
    def __init__(self, material, usuario, fecha_prestamo, fecha_devolucion_esperada):
        self.material = material
        self.usuario = usuario
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion_esperada = fecha_devolucion_esperada
        self.fecha_devolucion_real = None

    @property
    def activo(self):
        return self.fecha_devolucion_real is None

    def dias_retraso(self, fecha_real):
        return max(0, (fecha_real - self.fecha_devolucion_esperada).days)

    def registrar_devolucion(self, fecha_real):
        self.fecha_devolucion_real = fecha_real

    @classmethod
    def registrar_hoy(cls, material, usuario, dias_prestamo=None):
        hoy = date.today()
        if dias_prestamo is None:
            dias_prestamo = material.dias_prestamo()
        return cls(material, usuario, hoy, hoy + timedelta(days=dias_prestamo))

    def __str__(self):
        return f"Prestamo de {self.material.titulo} a {self.usuario.nombre}"


class ComprobantePrestamo:
    __slots__ = (
        "_libro_titulo",
        "_usuario_nombre",
        "_fecha_prestamo",
        "_fecha_devolucion",
    )

    def __init__(self, prestamo):
        self._libro_titulo = prestamo.material.titulo
        self._usuario_nombre = prestamo.usuario.nombre
        self._fecha_prestamo = prestamo.fecha_prestamo
        self._fecha_devolucion = prestamo.fecha_devolucion_esperada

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


class Biblioteca:
    def __init__(self, nombre, canal):
        self.nombre = nombre
        self._catalogo = {}      
        self._prestamos = []    
        self._canal = canal     

    def agregar_material(self, material):
        self._catalogo[material.isbn] = material

    def prestamos_activos_de(self, usuario):
        return [p for p in self._prestamos if p.usuario is usuario and p.activo]

    def prestar(self, isbn, usuario):
        if isbn not in self._catalogo:
            raise ValueError(f"ISBN {isbn} no esta en el catalogo")
        
        if len(self.prestamos_activos_de(usuario)) >= usuario.limite_prestamos():
            raise ValueError(f"{usuario.nombre} alcanzo su limite")
        
        material = self._catalogo[isbn]
        material.prestar()
        prestamo = Prestamo.registrar_hoy(material, usuario)
        self._prestamos.append(prestamo)
        
        self._canal.enviar(
            usuario.nombre, 
            f"Prestamo de {material.titulo}: devolver el {prestamo.fecha_devolucion_esperada}"
        )
        return prestamo

    def devolver(self, prestamo, fecha_real=None):
        if fecha_real is None:
            fecha_real = date.today()
        
        prestamo.registrar_devolucion(fecha_real)
        prestamo.material.devolver()
        
        dias_retraso = prestamo.dias_retraso(fecha_real)
        multa = prestamo.usuario.calcular_multa(dias_retraso)
        
        if multa > 0:
            self._canal.enviar(
                prestamo.usuario.nombre, 
                f"Multa por retraso de {dias_retraso} dias: ${multa}"
            )
        
        return multa


class ServicioSMS:  
    def __init__(self):
        self.enviados = []

    def enviar(self, destinatario, mensaje):
        self.enviados.append((destinatario, mensaje[:160]))


@runtime_checkable
class CanalNotificacion(Protocol):
    def enviar(self, destinatario, mensaje): ...


if __name__ == "__main__":
    print("--- PRUEBAS DE LA PRÁCTICA 4 ---\n")

  
    fisico = LibroFisico("Clean Code", "Robert C. Martin", "978-0132350884", 2, ubicacion="B-12")
    digital = RecursoDigital("Fluent Python", "Luciano Ramalho", "978-1492056355", 5, formato="EPUB")
    hibrido = LibroHibrido("Python 3 OOP", "Dusty Phillips", "978-1789615852", 3, ubicacion="C-03", formato="PDF")

  
    camila = Estudiante("Camila Ruiz", "1093812345")
    luis = Docente("Luis Mora", "1093800001")
    ana = Externo("Ana Gil", "1093800002")

    
    print("1. Polimorfismo de usuarios:")
    usuarios = [camila, luis, ana]
    for u in usuarios:
        print(f"{u}: limite {u.limite_prestamos()}, 3 dias tarde = ${u.calcular_multa(3)}")

   
    print("\n2. Pruebas de Biblioteca (Consola):")
    bib = Biblioteca("Biblioteca Jorge Roa Martinez", NotificadorConsola())
    bib.agregar_material(fisico)
    bib.agregar_material(digital)
    bib.agregar_material(hibrido)

    p1 = bib.prestar(fisico.isbn, camila)
    p2 = bib.prestar(digital.isbn, ana)

   
    try:
        bib.prestar(fisico.isbn, ana)
    except ValueError as e:
        print(f"Error esperado: {e}")

   
    tarde = p1.fecha_devolucion_esperada + timedelta(days=5)
    multa1 = bib.devolver(p1, tarde)
    print(f"Multa de Camila: ${multa1}")

    multa2 = bib.devolver(p2)
    print(f"Multa de Ana: ${multa2}")

    print("\n3. Pruebas con NotificadorCorreo:")
    correo = NotificadorCorreo()
    bib2 = Biblioteca("Biblioteca Central", correo)
    bib2.agregar_material(fisico)
    bib2.prestar(fisico.isbn, luis)
    print(f"Bandeja de salida: {correo.bandeja_salida}")

   
    print("\n4. Pruebas de Duck Typing y Protocol:")
    sms = ServicioSMS()
    print(f"isinstance(sms, Notificador): {isinstance(sms, Notificador)}")  # False
    print(f"isinstance(sms, CanalNotificacion): {isinstance(sms, CanalNotificacion)}")  # True
    
  
    bib3 = Biblioteca("Biblioteca SMS", sms)
    bib3.agregar_material(digital)
    bib3.prestar(digital.isbn, camila)
    print(f"Mensajes SMS enviados: {sms.enviados}")

   
    print("\n5. Prueba de abstracción:")
    try:
        Notificador()
    except TypeError as e:
        print(f"Error esperado al instanciar Notificador: {e}")

    print("\n--- FIN DE LAS PRUEBAS ---")
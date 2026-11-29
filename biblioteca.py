from datetime import date

from errores import LimitePrestamosError, PrestamoYaDevueltoError
from politicas import SIN_MULTA
from prestamo import Prestamo


class Biblioteca:
    def __init__(self, nombre, catalogo, canal, politicas):
        self.nombre = nombre
        self._catalogo = catalogo
        self._canal = canal
        self._politicas = politicas
        self._prestamos = []

    def prestamos_activos_de(self, usuario):
        return [p for p in self._prestamos if p.usuario is usuario and p.activo]

    def prestar(self, isbn, usuario):
        material = self._catalogo.buscar(isbn)
        if len(self.prestamos_activos_de(usuario)) >= usuario.limite_prestamos():
            raise LimitePrestamosError(usuario, usuario.limite_prestamos())
        material.prestar()
        prestamo = Prestamo.registrar_hoy(material, usuario)
        self._prestamos.append(prestamo)
        self._canal.enviar(
            usuario.nombre,
            f"Prestamo de {material.titulo}: devolver el {prestamo.fecha_devolucion_esperada}",
        )
        return prestamo

    def devolver(self, prestamo, fecha_real=None):
        if not prestamo.activo:
            raise PrestamoYaDevueltoError(prestamo)
        fecha_real = fecha_real or date.today()
        prestamo.registrar_devolucion(fecha_real)
        prestamo.material.devolver()

        politica = self._politicas.get(prestamo.usuario.tipo, SIN_MULTA)
        multa = politica.calcular(prestamo.dias_retraso(fecha_real))
        if multa > 0:
            self._canal.enviar(
                prestamo.usuario.nombre,
                f"Multa por {prestamo.material.titulo}: ${multa}",
            )
        return multa
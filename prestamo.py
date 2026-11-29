from datetime import date, timedelta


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
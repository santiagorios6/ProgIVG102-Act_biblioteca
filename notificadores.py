from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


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


class ServicioSMS:
    def __init__(self):
        self.enviados = []

    def enviar(self, destinatario, mensaje):
        self.enviados.append((destinatario, mensaje[:160]))


@runtime_checkable
class CanalNotificacion(Protocol):
    def enviar(self, destinatario, mensaje): ...
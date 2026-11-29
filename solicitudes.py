from errores import (
    LimitePrestamosError,
    MaterialNoEncontradoError,
    SinEjemplaresError,
)


def procesar_solicitudes(biblioteca, solicitudes):
    resumen = {"intentos": 0, "prestados": 0, "rechazadas": []}
    for isbn, usuario in solicitudes:
        try:
            biblioteca.prestar(isbn, usuario)
        except (MaterialNoEncontradoError, SinEjemplaresError, LimitePrestamosError) as error:
            resumen["rechazadas"].append((usuario.nombre, str(error)))
        else:
            resumen["prestados"] += 1
        finally:
            resumen["intentos"] += 1
    return resumen
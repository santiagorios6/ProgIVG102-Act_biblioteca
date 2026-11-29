from biblioteca import Biblioteca
from catalogo import Catalogo
from materiales import LibroFisico, RecursoDigital
from notificadores import NotificadorConsola, NotificadorCorreo
from politicas import MultaConGracia, MultaPorDia
from solicitudes import procesar_solicitudes
from usuarios import Docente, Estudiante, Externo


politicas = {
    "estudiante": MultaPorDia(500),
    "docente": MultaConGracia(300, 3),
    "externo": MultaPorDia(1000),
}

for tipo, politica in politicas.items():
    print(tipo, politica.calcular(5))


catalogo = Catalogo()
fisico = LibroFisico("Clean Code", "Robert C. Martin", "111", 1)
digital = RecursoDigital("Fluent Python", "Luciano Ramalho", "222", 2)
catalogo.agregar(fisico)
catalogo.agregar(digital)

bib = Biblioteca("Jorge Roa", catalogo, NotificadorConsola(), politicas)
camila = Estudiante("Camila", "001")
ana = Externo("Ana", "002")
luis = Docente("Luis", "003")

p1 = bib.prestar("111", camila)
print(f"Prestamo: {p1.material.titulo}")

try:
    bib.prestar("999", camila)
except Exception as e:
    print(f"{type(e).__name__}: {e}")

try:
    bib.prestar("111", ana)
except Exception as e:
    print(f"{type(e).__name__}: {e}")

try:
    bib.devolver(p1)
    bib.devolver(p1)
except Exception as e:
    print(f"{type(e).__name__}: {e}")

solicitudes = [("222", ana), ("222", ana), ("999", luis)]
print(procesar_solicitudes(bib, solicitudes))

correo = NotificadorCorreo()
bib2 = Biblioteca("Otra", catalogo, correo, politicas)
bib2.prestar("222", luis)
print(correo.bandeja_salida)
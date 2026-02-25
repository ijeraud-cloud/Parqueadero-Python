from user_parqueadero import RegistroParqueadero
from parqueadero import Parqueadero
import clase_carro

def iniciar_programa():
    clase_carro.imprimir_bienvenida()

    sistema = Parqueadero()

    cliente1 = RegistroParqueadero("17172612712", "David Rios", "Admin", "acb1234", "", "Blanco", "N-01", "2026-02-16", "09:45")
    cliente2 = RegistroParqueadero("213123214124", "Jeishon Kun", "Cliente", "ZKL324", "SUV", "negro", "A-05", "2026-02-16", "10:25")
    cliente3 = RegistroParqueadero("2318743187", "Jairo", "Cliente", "KYM894", "Pickup", "Azul", "O-12", "2026-02-17", "10:00")
    cliente4 = RegistroParqueadero("38782327828", "Luz maria", "Cliente", "DER283", "Hatchback", "Violeta", "Z-03", "2026-02-18", "11:20")

    sistema.agregar_registro(cliente1)
    sistema.agregar_registro(cliente2)
    sistema.agregar_registro(cliente3)
    sistema.agregar_registro(cliente4)

    sistema.registrar_salida("KYM894", "12:30")

    sistema.mostrar_todo()

if __name__ == "__main__":
    iniciar_programa()
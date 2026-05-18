import random

# Función para generar goles aleatorios
def generar_goles():
    goles = random.randint(0, 5)
    return goles

# Función para determinar el ganador
def determinar_ganador(equipo1, equipo2, goles1, goles2):

    if goles1 > goles2:
        return equipo1

    elif goles2 > goles1:
        return equipo2

    else:
        return "Empate"

# Función principal del programa
def simular_partido():

    print("\nSIMULADOR BÁSICO DE PARTIDOS\n")

    # Solicitar nombres de equipos
    equipo1 = input("Ingrese el nombre del equipo 1: ")
    equipo2 = input("Ingrese el nombre del equipo 2: ")

    # Generar goles aleatorios
    goles1 = generar_goles()
    goles2 = generar_goles()

    # Determinar ganador
    ganador = determinar_ganador(equipo1, equipo2, goles1, goles2)

    # Mostrar resultado final
    print("\nRESULTADO FINAL:\n")
    print(equipo1, goles1, "-", goles2, equipo2)

    # Mostrar ganador o empate
    if ganador == "Empate":
        print("El partido terminó en empate.")

    else:
        print("Ganador:", ganador)

# Ejecutar programa
simular_partido()
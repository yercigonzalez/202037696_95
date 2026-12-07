"""Tarea 2 - Escenario 1: Control de temperatura en autoclave (MAX31855).

Curso: Lenguajes Interpretados (202037696) - UNAD, Grupo 95.
Estudiante: Yerci Stephanny Gonzalez Barrera.
"""

TEMP_CRITICA_C = 130.0
TEMP_MIN_ESTERILIZACION_C = 115.0
TEMP_MAX_ESTERILIZACION_C = 121.0


def simular_autoclave(temp_inicial=100.0, max_ciclos=20):
    """Ejecuta el ciclo de control termico priorizando la parada critica."""
    sistema_activo = True
    temperatura = float(temp_inicial)
    ciclos = 0

    while sistema_activo and ciclos < max_ciclos:
        ciclos += 1
        print(f"Lectura actual del sensor: {temperatura}°C")

        if temperatura > TEMP_CRITICA_C:
            print("ALERTA CRITICA: Parada de emergencia")
            sistema_activo = False
        elif temperatura < TEMP_MIN_ESTERILIZACION_C:
            print("Estado: Calentando autoclave")
            temperatura += 2.0
        elif temperatura <= TEMP_MAX_ESTERILIZACION_C:
            print("Estado: Fase estable de esterilizacion")
            temperatura += 1.0
        else:
            print("Estado: Enfriamiento activo")
            temperatura -= 3.0


if __name__ == "__main__":
    simular_autoclave()

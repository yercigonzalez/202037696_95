"""Tarea 4 - Escenario 5: Control de posicionamiento de servomotores.

Curso: Lenguajes Interpretados (202037696) - UNAD, Grupo 95.
Estudiante: Yerci Stephanny Gonzalez Barrera.
"""

ANGULOS_MUESTRA = [45.5, 90.2, 12.3, 179.9] * 4000
ANGULO_MINIMO = 0
ANGULO_MAXIMO = 180


def procesar_coordenadas_servo(lecturas=ANGULOS_MUESTRA):
    """Convierte angulos flotantes a enteros dentro del rango 0-180."""
    angulos_validos = []

    for angulo in lecturas:
        if ANGULO_MINIMO <= angulo <= ANGULO_MAXIMO:
            angulos_validos.append(int(angulo))
        else:
            print(
                f"Alerta de hardware: angulo {angulo}° fuera de "
                f"rango ({ANGULO_MINIMO}°-{ANGULO_MAXIMO}°)."
            )

    return angulos_validos


if __name__ == "__main__":
    muestras_prueba = [45.5, 90.2, 195.0, 179.9]
    resultado = procesar_coordenadas_servo(muestras_prueba)
    print(f"Angulos validos procesados: {resultado}")

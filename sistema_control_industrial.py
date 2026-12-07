"""Sistema integrado de control y monitoreo industrial en Python.

Consolida los modulos desarrollados en el curso Lenguajes Interpretados
(UNAD - 202037696, Grupo 95) bajo el estandar PEP 8:
    - Modulo 1 (Tarea 2): Control termico de autoclave (MAX31855).
    - Modulo 2 (Tarea 3): Mapa de registros de inclinometro (MPU6050).
    - Modulo 3 (Tarea 4): Posicionamiento angular de servomotores.
"""

# Constantes fisicas y operativas (Modulo 1: Autoclave MAX31855)
TEMP_CRITICA_C = 130.0
TEMP_MIN_ESTERILIZACION_C = 115.0
TEMP_MAX_ESTERILIZACION_C = 121.0
PASO_CALENTAMIENTO_C = 2.0
PASO_ESTERILIZACION_C = 1.0
PASO_ENFRIAMIENTO_C = 3.0

# Mapa de registros hexadecimales (Modulo 2: Sensor MPU6050)
REGISTROS_MPU6050 = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": [0x00, 0x40],
        "sampling_rate": 100,
    },
}
MAX_INTENTOS_CONSULTA = 3

# Constantes de posicionamiento angular (Modulo 3: Servomotores)
ANGULOS_MUESTRA = [45.5, 90.2, 12.3, 179.9] * 4000
ANGULO_MINIMO_GRADOS = 0
ANGULO_MAXIMO_GRADOS = 180


def simular_control_autoclave(temp_inicial=100.0, max_ciclos=15):
    """Simula la logica de control termico del sensor MAX31855.

    Prioriza la parada critica por sobrecalentamiento (> 130 C) y regula
    los estados de calentamiento, esterilizacion estable y enfriamiento.
    """
    sistema_activo = True
    temperatura_actual = float(temp_inicial)
    ciclos_ejecutados = 0
    historial_estados = []

    while sistema_activo and ciclos_ejecutados < max_ciclos:
        ciclos_ejecutados += 1
        if temperatura_actual > TEMP_CRITICA_C:
            estado = "ALERTA CRITICA: Parada de emergencia"
            sistema_activo = False
        elif temperatura_actual < TEMP_MIN_ESTERILIZACION_C:
            estado = "Estado: Calentando autoclave"
            temperatura_actual += PASO_CALENTAMIENTO_C
        elif temperatura_actual <= TEMP_MAX_ESTERILIZACION_C:
            estado = "Estado: Fase estable de esterilizacion"
            temperatura_actual += PASO_ESTERILIZACION_C
        else:
            estado = "Estado: Enfriamiento activo"
            temperatura_actual -= PASO_ENFRIAMIENTO_C

        historial_estados.append((round(temperatura_actual, 1), estado))

    return historial_estados


def consultar_registro_mpu(direccion_hex, mapa_registros=None):
    """Consulta de forma segura un registro del sensor MPU6050.

    Utiliza el metodo .get() para prevenir excepciones KeyError ante
    direcciones inexistentes en el mapa de memoria del dispositivo.
    """
    registros = mapa_registros or REGISTROS_MPU6050
    direccion_limpia = str(direccion_hex).strip()
    return registros.get(direccion_limpia)


def ejecutar_consulta_interactiva():
    """Solicita direcciones hexadecimales con limite de intentos."""
    intentos_fallidos = 0

    while intentos_fallidos < MAX_INTENTOS_CONSULTA:
        direccion = input(
            "Ingrese la direccion hexadecimal (ej. 0x3B): "
        ).strip()
        resultado = consultar_registro_mpu(direccion)

        if resultado:
            print(f"[EXITO] Registro en {direccion}: {resultado}")
            return resultado

        intentos_fallidos += 1
        restantes = MAX_INTENTOS_CONSULTA - intentos_fallidos
        print(
            f"[AVISO] Direccion '{direccion}' no existe. "
            f"Intentos restantes: {restantes}"
        )

    print("[BLOQUEO DE SEGURIDAD] Limite de intentos alcanzado.")
    return None


def procesar_coordenadas_servo(lecturas=ANGULOS_MUESTRA):
    """Convierte angulos flotantes a enteros dentro del rango 0-180.

    Elimina conversiones redundantes a texto y emite una alerta de
    hardware cuando una lectura excede el limite mecanico del servo.
    """
    angulos_validos = []

    for angulo in lecturas:
        if ANGULO_MINIMO_GRADOS <= angulo <= ANGULO_MAXIMO_GRADOS:
            angulos_validos.append(int(angulo))
        else:
            print(
                f"Alerta de hardware: angulo {angulo} fuera de "
                f"rango ({ANGULO_MINIMO_GRADOS}-{ANGULO_MAXIMO_GRADOS})."
            )

    return angulos_validos


def main():
    """Ejecuta una prueba funcional integrada de los tres modulos."""
    print("=== 1. Control Termico Autoclave (MAX31855) ===")
    for temp, estado in simular_control_autoclave(100.0, max_ciclos=5):
        print(f"Lectura: {temp} C -> {estado}")

    print("\n=== 2. Consulta Segura de Registros (MPU6050) ===")
    for direccion in ("0x3B", "0x6B", "0x99"):
        datos = consultar_registro_mpu(direccion)
        print(f"Direccion {direccion}: {datos or 'No encontrada'}")

    print("\n=== 3. Posicionamiento de Servomotores (PEP 8) ===")
    muestras_prueba = [45.5, 90.2, 195.0, 179.9]
    resultado_servo = procesar_coordenadas_servo(muestras_prueba)
    print(f"Angulos validos procesados: {resultado_servo}")


if __name__ == "__main__":
    main()
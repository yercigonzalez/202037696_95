"""Tarea 3 - Escenario 2: Mapa de registros del sensor MPU6050.

Curso: Lenguajes Interpretados (202037696) - UNAD, Grupo 95.
Estudiante: Yerci Stephanny Gonzalez Barrera.
"""

REGISTRO_MPU = {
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
MAX_INTENTOS = 3


def consultar_registro():
    """Consulta registros hexadecimales de forma segura usando .get()."""
    intentos = 0

    while intentos < MAX_INTENTOS:
        direccion = input(
            "Ingrese la direccion hexadecimal del registro (ej. 0x3B): "
        ).strip()
        resultado = REGISTRO_MPU.get(direccion)

        if resultado:
            print(f"\n[EXITO] Registro encontrado en {direccion}:")
            for clave, valor in resultado.items():
                print(f"  - {clave}: {valor}")
            return resultado

        intentos += 1
        restantes = MAX_INTENTOS - intentos
        print(
            f"[AVISO] La direccion '{direccion}' no existe. "
            f"Intentos restantes: {restantes}"
        )

    print(
        "\n[BLOQUEO DE SEGURIDAD] Limite de intentos alcanzado. "
        "Cerrando consulta segura."
    )
    return None


if __name__ == "__main__":
    consultar_registro()

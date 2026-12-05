"""Sistema integrado de supervisión de planta (Tareas 2, 3 y 4)."""

from alerta_sobrecorriente import medir_rendimiento
from control_autoclave import ejecutar_control_autoclave
from control_baterias import simular_banco_baterias
from controlador_carga_fotovoltaica import consultar_registro_mppt
from inversores_solares import validar_frecuencia_red
from registros_mpu6050 import consultar_registro_mpu
from registros_sdm630 import consulta_interactiva
from sensor_ultrasonico import supervisar_nivel_tanque
from servos import ejecutar_servos

FRECUENCIAS_PRUEBA_HZ = [60.1, 59.9, 60.0, 59.6, 60.4, 61.2, 58.8]

MENU = """
=== Supervisión de planta - Grupo 83 ===
1. Simular banco de baterías (Tarea 2)
2. Simular control térmico del autoclave MAX31855 (Tarea 2)
3. Simular nivel de tanque con sensor ultrasónico (Tarea 2)
4. Consultar registro SDM630 (Tarea 3)
5. Consultar registro MPU6050 (Tarea 3)
6. Consultar registro del controlador MPPT Phocos (Tarea 3)
7. Procesar ángulos de servomotores (Tarea 4)
8. Evaluar alertas de sobrecorriente O(1) (Tarea 4)
9. Validar frecuencia de red del inversor solar (Tarea 4)
0. Salir
"""


def ejecutar_inversor() -> None:
    """Valida un historial de frecuencias de ejemplo."""
    validar_frecuencia_red(FRECUENCIAS_PRUEBA_HZ)


def main() -> None:
    """Muestra el menú hasta que el operario elija salir."""
    acciones = {
        "1": simular_banco_baterias,
        "2": ejecutar_control_autoclave,
        "3": supervisar_nivel_tanque,
        "4": consulta_interactiva,
        "5": consultar_registro_mpu,
        "6": consultar_registro_mppt,
        "7": ejecutar_servos,
        "8": medir_rendimiento,
        "9": ejecutar_inversor,
    }
    while True:
        opcion = input(MENU + "Opción: ").strip()
        if opcion == "0":
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("Opción no válida.")
            continue
        accion()


if __name__ == "__main__":
    main()

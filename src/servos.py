"""Módulo de posicionamiento de servomotores (Tarea 4)."""

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo(
    angulos: list[float] | None = None,
) -> list[int]:
    """Convierte los ángulos del robot a valores enteros."""
    if angulos is None:
        angulos = ANGULOS_EJE_ROBOT
    return [int(angulo) for angulo in angulos]


def ejecutar_servos() -> None:
    """Procesa las lecturas simuladas y muestra el total."""
    resultado = procesar_coordenadas_servo()
    print(f"{len(resultado)} ángulos procesados")


if __name__ == "__main__":
    ejecutar_servos()

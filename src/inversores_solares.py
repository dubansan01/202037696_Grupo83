"""Validación de frecuencia de red para un inversor solar."""

FRECUENCIA_MIN_HZ = 59.5
FRECUENCIA_MAX_HZ = 60.5


def validar_frecuencia_red(frecuencias_nodo: list[float]) -> bool:
    """Evalúa las frecuencias del nodo y reporta desfases fuera de rango.

    Imprime una alerta por cada valor por debajo de 59.5 Hz o por
    encima de 60.5 Hz. Retorna ``True`` al finalizar el recorrido.
    """
    for frecuencia in frecuencias_nodo:
        if not FRECUENCIA_MIN_HZ <= frecuencia <= FRECUENCIA_MAX_HZ:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
    return True


if __name__ == "__main__":
    # Prueba con una lista masiva (4000 elementos)
    historial_frecuencias = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    validar_frecuencia_red(historial_frecuencias)

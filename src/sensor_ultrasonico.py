"""Módulo de supervisión de nivel de tanque con sensor ultrasónico."""

NIVEL_INICIAL_PCT = 13
NIVEL_BAJO_PCT = 15
NIVEL_ALTO_PCT = 85
PASO_PCT = 3


def supervisar_nivel_tanque(nivel: int = NIVEL_INICIAL_PCT) -> None:
    """Simula el control de la bomba hasta una falla o tanque lleno."""
    monitoreo = True
    while monitoreo:
        if nivel in (0, 100):
            print(f"ERROR: Falla de lectura del sensor ({nivel}%)")
            monitoreo = False
        elif nivel < NIVEL_BAJO_PCT:
            print(f"Control: Bomba encendida - Nivel bajo ({nivel}%)")
            nivel += PASO_PCT
        elif nivel <= NIVEL_ALTO_PCT:
            print(f"Control: Operación hidráulica normal ({nivel}%)")
            nivel += PASO_PCT
        else:
            print(f"Control: Bomba apagada - Tanque lleno ({nivel}%)")
            monitoreo = False


if __name__ == "__main__":
    supervisar_nivel_tanque()

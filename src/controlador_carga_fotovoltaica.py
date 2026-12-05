"""Consulta de registros simulados del controlador de carga Phocos MPPT."""

MAX_INTENTOS = 2

REGISTROS_MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def buscar_registro(consulta: str) -> dict | None:
    """Busca por clave hexadecimal y, si no coincide, por hardware."""
    resultado = REGISTROS_MPPT_PHOCOS.get(consulta)
    if resultado:
        return resultado
    for datos in REGISTROS_MPPT_PHOCOS.values():
        if datos.get("hardware_source") == consulta.upper():
            return datos
    return None


def consultar_registro_mppt() -> None:
    """Pide el nombre o registro del hardware con intentos limitados."""
    for _ in range(MAX_INTENTOS):
        consulta = input(
            "Escribe el nombre o registro del hardware: "
        ).strip()
        resultado = buscar_registro(consulta)
        if resultado:
            print("\n¡Registro encontrado!")
            print("Hardware:", resultado.get("hardware_source"))
            print("Valor seguro:", resultado.get("max_safe_value"))
            print("Sistema:", resultado.get("system_flag"))
            return
        print("No se encontró el registro. Intenta de nuevo.")
    print("\nLímite de intentos alcanzado. Fin del programa.")


if __name__ == "__main__":
    consultar_registro_mppt()

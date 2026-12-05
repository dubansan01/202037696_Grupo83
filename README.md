# 202037696_Grupo83

Sistema integrado de supervisión de planta industrial.
Curso Lenguajes Interpretados (UNAD, cód. 202037696) - Tarea 5.

## Estructura

| Archivo | Origen | Función |
|---|---|---|
| `src/control_baterias.py` | Tarea 2 | Protección del banco de baterías |
| `src/control_autoclave.py` | Tarea 2 | Lazo de control térmico del autoclave (MAX31855) |
| `src/sensor_ultrasonico.py` | Tarea 2 | Control de nivel de tanque con sensor ultrasónico |
| `src/registros_sdm630.py` | Tarea 3 | Diccionario anidado y consulta del analizador SDM630 |
| `src/registros_mpu6050.py` | Tarea 3 | Consulta segura de registros del sensor MPU6050 |
| `src/controlador_carga_fotovoltaica.py` | Tarea 3 | Consulta de registros del controlador MPPT Phocos |
| `src/servos.py` | Tarea 4 | Conversión optimizada de ángulos de servomotores |
| `src/medir_tiempos.py` | Tarea 4 | Medición de tiempo: versión original vs. optimizada |
| `src/alerta_sobrecorriente.py` | Tarea 4 | Alertas de sobrecorriente con búsqueda O(1) |
| `src/inversores_solares.py` | Tarea 4 | Validación de frecuencia de red del inversor |
| `src/main.py` | Tarea 5 | Menú que integra todos los módulos |

## Uso

Requiere Python 3.10 o superior.

    python src/main.py

## Normas de estilo (PEP 8)

- 4 espacios de indentación
- Variables y funciones en `snake_case`, constantes en `MAYUSCULAS`
- Líneas de máximo 79 caracteres
- Docstring en cada módulo y función, con type hints
- Sin código ejecutable suelto: todo en funciones y bajo
  `if __name__ == "__main__":`

## Flujo de trabajo con Git

    git clone <url-del-repo>
    git checkout -b aporte-<nombre>
    git add .
    git commit -m "Agrega módulo de <tarea>"
    git push origin aporte-<nombre>

# Mini SIEM Casero

Este proyecto simula un SIEM básico en Python:

- Lee un archivo de logs (logs.txt)
- Detecta intentos de login fallidos
- Genera una alerta si hay más de 3 intentos

## Cómo usar

1. Guardar un archivo logs.txt con eventos simulados.
2. Ejecutar python siem_casero.py.
3. Ver la cantidad de intentos y posibles alertas.

## Ejemplo de salida

Total intentos fallidos: 4
⚠️ ALERTA: múltiples intentos fallidos detectados
Presiona Enter para salir...

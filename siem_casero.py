# siem_casero.py
with open("logs.txt") as f:
    logs = f.readlines()

# Buscar intentos fallidos
failed = [line for line in logs if "Failed login" in line]

print("Total intentos fallidos:", len(failed))

# Regla simple: más de 3 intentos = alerta
if len(failed) > 3:
    print("⚠️ ALERTA: múltiples intentos fallidos detectados")
    input('Presiona Enter para salir..')
    

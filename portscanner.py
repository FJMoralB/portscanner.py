import sys
import socket
from datetime import datetime

# Definir el objetivo
if len(sys.argv) == 2:
    target = socket.gethostbyname(sys.argv[1]) # Traducir hostname a IPv4
else:
    print("Cantidad de argumentos inválida.")
    print("Sintaxis: python3 portscanner.py <ip>")
    sys.exit()

# Banner
print("-" * 50)
print(f"Escaneando objetivo: {target}")
print(f"Hora de inicio: {str(datetime.now())}")
print("-" * 50)

try:
    # Escanear puertos del 1 al 1024 (puedes cambiar el rango)
    for port in range(1, 1025):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1) # Timeout de 1 seg
        result = s.connect_ex((target, port)) # Devuelve 0 si está abierto
        if result == 0:
            print(f"Puerto {port} está ABIERTO")
        s.close()

except KeyboardInterrupt:
    print("\nSaliendo del programa.")
    sys.exit()
except socket.gaierror:
    print("No se pudo resolver el hostname.")
    sys.exit()
except socket.error:
    print("No se pudo conectar al servidor.")
    sys.exit()
    
import time

ruta = "data/logs/logs_simulados.txt"

ips = ["192.168.1.50", "192.168.1.60"]

for i in range(10):
    with open(ruta, "a") as f:
        f.write(f"Failed password for admin from {ips[i % 2]}\n")
    
    print("Intento generado...")
    time.sleep(1)


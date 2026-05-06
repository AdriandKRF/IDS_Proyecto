from src.core.log_analyzer import analizar_logs
from src.core.inference_engine import ejecutar_reglas

def cargar_logs(ruta):
    with open(ruta, "r") as f:
        return f.readlines()


def main():
    print("=== SISTEMA EXPERTO IDS ===")

    ruta_logs = "data/logs/logs_simulados.txt"
    logs = cargar_logs(ruta_logs)

    data = analizar_logs(logs)
    alertas = ejecutar_reglas(data)

    print("\n--- RESULTADOS ---")
    if alertas:
        for alerta in alertas:
            print(alerta)
    else:
        print("No se detectaron amenazas")

if __name__ == "__main__":
    main()
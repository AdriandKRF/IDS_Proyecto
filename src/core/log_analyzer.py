from collections import defaultdict
from src.utils.helpers import extraer_ip, extraer_usuario

def analizar_logs(logs):
    intentos_fallidos = 0
    intentos_por_ip = defaultdict(int)
    usuarios_afectados = set()
    login_exitoso = False

    for linea in logs:
        if "Failed password" in linea:
            intentos_fallidos += 1

            ip = extraer_ip(linea)
            usuario = extraer_usuario(linea)

            if ip:
                intentos_por_ip[ip] += 1
            if usuario:
                usuarios_afectados.add(usuario)

        if "Accepted password" in linea:
            login_exitoso = True

    return {
        "intentos_fallidos": intentos_fallidos,
        "intentos_por_ip": intentos_por_ip,
        "usuarios_afectados": usuarios_afectados,
        "login_exitoso": login_exitoso
    }
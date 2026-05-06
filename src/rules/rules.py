def regla_fuerza_bruta(data):
    if data["intentos_fallidos"] > 5:
        return "ALERTA: Posible ataque de fuerza bruta"
    return None


def regla_ip_sospechosa(data):
    alertas = []
    for ip, count in data["intentos_por_ip"].items():
        if count > 3:
            alertas.append(f"ALERTA: IP sospechosa -> {ip}")
    return alertas


def regla_ataque_multiusuario(data):
    if len(data["usuarios_afectados"]) > 3:
        return "ALERTA: Ataque dirigido a multiples usuarios"
    return None


def regla_login_sospechoso(data):
    if data["login_exitoso"]:
        return "ALERTA: Login exitoso detectado, verificar legitimidad"
    return None
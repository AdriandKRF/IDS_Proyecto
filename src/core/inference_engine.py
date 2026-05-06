from src.rules.rules import (
    regla_fuerza_bruta,
    regla_ip_sospechosa,
    regla_ataque_multiusuario,
    regla_login_sospechoso
)

def ejecutar_reglas(data):
    resultados = []

    r1 = regla_fuerza_bruta(data)
    if r1:
        resultados.append(r1)

    r2 = regla_ataque_multiusuario(data)
    if r2:
        resultados.append(r2)

    r3 = regla_login_sospechoso(data)
    if r3:
        resultados.append(r3)

    r4 = regla_ip_sospechosa(data)
    resultados.extend(r4)

    return resultados
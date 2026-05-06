import re

def extraer_ip(linea):
    match = re.search(r'(\d+\.\d+\.\d+\.\d+)', linea)
    return match.group(1) if match else None

def extraer_usuario(linea):
    match = re.search(r'for (\w+)', linea)
    return match.group(1) if match else None

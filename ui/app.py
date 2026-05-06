import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import time

from src.core.log_analyzer import analizar_logs
from src.core.inference_engine import ejecutar_reglas
from src.ml.anomaly_detector import detectar_anomalias


def cargar_logs(ruta):
    try:
        with open(ruta, "r") as f:
            return f.readlines()
    except:
        return []


st.set_page_config(page_title="IDS Inteligente", layout="wide")


st.title(" IDS Inteligente Híbrido")
st.markdown("##  Sistema de deteccion de instrusos con ML")
st.markdown("Monitoreo inteligente en tiempo real para entornos vulnerables")


st.sidebar.header(" Configuración")

usar_logs_reales = st.sidebar.checkbox("logs del sistema")

if usar_logs_reales:
    ruta_logs = "/var/log/auth.log"
else:
    ruta_logs = st.sidebar.text_input(
        "Ruta logs",
        "data/logs/logs_simulados.txt"
    )

modo_tiempo_real = st.sidebar.checkbox("Modo tiempo real")
intervalo = st.sidebar.slider("Intervalo (segundos)", 1, 10, 3)


#funcion principal
def ejecutar():
    logs = cargar_logs(ruta_logs)

    if not logs:
        st.error("No se pudieron cargar los logs")
        return

    data = analizar_logs(logs)
    alertas = ejecutar_reglas(data)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Intentos fallidos", data["intentos_fallidos"])
    col2.metric("IPs detectadas", len(data["intentos_por_ip"]))
    col3.metric("Usuarios", len(data["usuarios_afectados"]))
    col4.metric("Login exitoso", "Sí" if data["login_exitoso"] else "No")

    


    st.subheader(" Nivel de Riesgo del Sistema")

    riesgo = 0

    if data["intentos_fallidos"] > 5:
        riesgo += 2

    if len(data["intentos_por_ip"]) > 2:
        riesgo += 1

    if data["login_exitoso"]:
        riesgo += 1

    if riesgo >= 3:
        st.error(" Riesgo ALTO")
    elif riesgo == 2:
        st.warning(" Riesgo MEDIO")
    else:
        st.success(" Riesgo BAJO")

    # GRÁFICO IPs
    st.subheader(" Actividad por IP")

    if data["intentos_por_ip"]:
        df = pd.DataFrame(
            list(data["intentos_por_ip"].items()),
            columns=["IP", "Intentos"]
        )

        df = df.sort_values(by="Intentos", ascending=False)
        st.bar_chart(df.set_index("IP"))



    # alertass
    st.subheader(" Alertas")

    if alertas:
        for alerta in alertas:
            if "fuerza bruta" in alerta.lower():
                st.error(" " + alerta)
            elif "ip sospechosa" in alerta.lower():
                st.warning(" " + alerta)
            else:
                st.info(" " + alerta)
    else:
        st.success("Sistema estable")

    # ML - DETECCIÓN DE ANOMALÍAS
    st.subheader(" Detección Inteligente")

    anomalias = detectar_anomalias(data)

    if anomalias:
        for a in anomalias:
            st.warning(" " + a)
    else:
        st.success("No se detectaron anomalías")

    
    
    with st.expander(" Ver logs"):
        st.text("".join(logs))




if not modo_tiempo_real:
    if st.button(" Analizar"):
        ejecutar()





else:
    st.warning(" Modo tiempo real activo")
    placeholder = st.empty()

    while True:
        with placeholder.container():
            ejecutar()
        time.sleep(intervalo)
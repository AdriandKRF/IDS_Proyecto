import numpy as np
from sklearn.ensemble import IsolationForest

def preparar_datos(data):
    features = []

    for ip, intentos in data["intentos_por_ip"].items():
        features.append([
            intentos,
            len(data["usuarios_afectados"]),
            data["intentos_fallidos"]
        ])

    if not features:
        return None

    return np.array(features)


def detectar_anomalias(data):
    X = preparar_datos(data)

    if X is None:
        return []

    modelo = IsolationForest(
        contamination=0.25,
        n_estimators=100,
        random_state=42
    )

    modelo.fit(X)

    predicciones = modelo.predict(X)

    anomalias = []

    for i, pred in enumerate(predicciones):
        if pred == -1:
            anomalias.append(
                f"Comportamiento anómalo detectado, patrón fuera de lo normal"
            )

    return anomalias
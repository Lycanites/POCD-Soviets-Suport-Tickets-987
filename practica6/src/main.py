import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # solo guardar, nunca mostrar
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

TEMA = "tickets_soporte"
PAREJA = "Rivera Vallejo Axel y Hernandez Castañeda Andre Alain"
SEED = 987

COL_CATEGORICA = "categoria_problema"
COL_NUM_1 = "tiempo_resolucion_hrs"
COL_NUM_2 = "nivel_prioridad"
COL_TEXTO = "descripcion_ticket"

# Etiquetas de los ejes, con unidades (las figuras si llevan acentos)
ETIQUETAS = {
    COL_NUM_1: "Tiempo de resolución (horas)",
    COL_NUM_2: "Nivel de prioridad (escala del ticket)",
    COL_CATEGORICA: "Categoría del problema",
}
ETIQUETA_PROMEDIO = "Tiempo promedio de resolución (horas)"

# Ruta relativa al archivo del script: sube dos niveles y entra a practica5/
RAIZ = Path(__file__).resolve().parents[2]
ARCHIVO_ENTRADA = RAIZ / "practica5" / "resultados" / f"{TEMA}-limpio.csv"
DIR_RESULTADOS = RAIZ / "practica6" / "resultados"

DIAS = {
    "Monday": "lunes", "Tuesday": "martes", "Wednesday": "miercoles",
    "Thursday": "jueves", "Friday": "viernes", "Saturday": "sabado", "Sunday": "domingo",
}
ORDEN_DIAS = list(DIAS.values())


def cargar_y_derivar(ruta):
    df = pd.read_csv(ruta)
    df["timestamp"] = pd.to_datetime(df["timestamp"], format="%Y-%m-%d %H:%M:%S")
    df["mes"] = df["timestamp"].dt.month
    df["dia_semana"] = df["timestamp"].dt.dayofweek          # 0 = lunes
    df["dia_nombre"] = df["timestamp"].dt.day_name().map(DIAS)
    df["hora"] = df["timestamp"].dt.hour
    df["longitud_texto"] = df[COL_TEXTO].str.len()

    # Verificacion de rangos (los NaT se ignoran)
    assert df["mes"].dropna().between(1, 12).all()
    assert df["dia_semana"].dropna().between(0, 6).all()
    assert df["hora"].dropna().between(0, 23).all()
    # 2024-01-01 fue lunes
    assert pd.Timestamp("2024-01-01").dayofweek == 0
    return df


def describir_columna(serie):
    return {
        "columna": serie.name,
        "media": float(serie.mean()),
        "desviacion_estandar": float(serie.std()),
        "minimo": float(serie.min()),
        "percentil_25": float(serie.quantile(0.25)),
        "mediana": float(serie.median()),
        "percentil_75": float(serie.quantile(0.75)),
        "maximo": float(serie.max()),
        "sesgo": float(serie.skew()),
    }


def outliers_iqr(serie):
    q1, q3 = serie.quantile(0.25), serie.quantile(0.75)
    iqr = q3 - q1
    inf, sup = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    n = int(((serie < inf) | (serie > sup)).sum())
    return {
        "Q1": float(q1), "Q3": float(q3), "IQR": float(iqr),
        "limite_inferior": float(inf), "limite_superior": float(sup),
        "n_outliers": n, "porcentaje": 100 * n / serie.notna().sum(),
    }


def main():
    df = cargar_y_derivar(ARCHIVO_ENTRADA)
    print("Filas:", len(df))
    print(describir_columna(df[COL_NUM_1]))
    print(describir_columna(df[COL_NUM_2]))
    print(outliers_iqr(df[COL_NUM_1]))
    print(outliers_iqr(df[COL_NUM_2]))


if __name__ == "__main__":
    main()

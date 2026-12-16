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


def interpretar_r(r):
    a = abs(r)
    fuerza = "debil" if a < 0.3 else ("moderada" if a <= 0.7 else "fuerte")
    signo = "positiva" if r >= 0 else "negativa"
    return f"{fuerza} {signo}"


def correlacion(df):
    r = df[COL_NUM_1].corr(df[COL_NUM_2])
    # Correlacion dentro de cada categoria (no va en el JSON, va en el README)
    por_grupo = pd.Series({
        cat: g[COL_NUM_1].corr(g[COL_NUM_2])
        for cat, g in df.groupby(COL_CATEGORICA)
    })
    info = {
        "columnas": [COL_NUM_1, COL_NUM_2],
        "coeficiente_pearson": float(r),
        "interpretacion": interpretar_r(r),
    }
    return info, por_grupo


def tendencia_temporal(df):
    por_mes = df.groupby("mes")[COL_NUM_1].agg(["mean", "count"])
    por_dia = df.groupby("dia_nombre")[COL_NUM_1].agg(["mean", "count"]).reindex(ORDEN_DIAS)
    por_hora = df.groupby("hora")[COL_NUM_1].agg(["mean", "count"])

    info = {
        "promedio_por_mes": {str(int(k)): float(v) for k, v in por_mes["mean"].items()},
        "mes_pico": int(por_mes["mean"].idxmax()),
        "promedio_por_dia_semana": {k: float(v) for k, v in por_dia["mean"].items()},
        "dia_pico": por_dia["mean"].idxmax(),
        "promedio_por_hora": {str(int(k)): float(v) for k, v in por_hora["mean"].items()},
        "hora_pico": int(por_hora["mean"].idxmax()),
    }
    conteos = {"mes": por_mes, "dia": por_dia, "hora": por_hora}
    return info, conteos


def redondear(obj):
    if isinstance(obj, dict):
        return {k: redondear(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [redondear(v) for v in obj]
    if hasattr(obj, "item"):
        obj = obj.item()
    if isinstance(obj, float):
        return round(obj, 2)
    return obj


def main():
    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)
    df = cargar_y_derivar(ARCHIVO_ENTRADA)

    info_corr, corr_grupo = correlacion(df)
    info_tend, conteos = tendencia_temporal(df)

    resultado = {
        "archivo": ARCHIVO_ENTRADA.name,
        "pareja": PAREJA,
        "seed": SEED,
        "n_filas": len(df),
        "estadisticas_numerica_1": describir_columna(df[COL_NUM_1]),
        "estadisticas_numerica_2": describir_columna(df[COL_NUM_2]),
        "outliers_iqr": {
            "numerica_1": outliers_iqr(df[COL_NUM_1]),
            "numerica_2": outliers_iqr(df[COL_NUM_2]),
        },
        "correlacion": info_corr,
        "tendencia_temporal": info_tend,
        "variables_derivadas": {
            "hora_extraida_de": "timestamp",
            "dia_semana_extraido_de": "timestamp",
            "mes_extraido_de": "timestamp",
            "longitud_texto_de": COL_TEXTO,
        },
    }
    with open(DIR_RESULTADOS / "eda_estadisticas.json", "w", encoding="utf-8") as f:
        json.dump(redondear(resultado), f, indent=2, ensure_ascii=False)

    # Informacion de apoyo para el README (no va en el JSON)
    print("Correlacion dentro de cada categoria:")
    print(corr_grupo.round(3).to_string())
    for nombre, tabla in conteos.items():
        print(f"\nPromedio y conteo por {nombre}:")
        print(tabla.round(2).to_string())


if __name__ == "__main__":
    main()

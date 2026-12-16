import json
import re
from pathlib import Path

import pandas as pd

TEMA = "tickets_soporte"
PAREJA = "Rivera Vallejo Axel y Hernandez Castañeda Andre Alain"
SEED = 987

COL_CATEGORICA = "categoria_problema"
COL_NUM_1 = "tiempo_resolucion_hrs"
COL_NUM_2 = "nivel_prioridad"
COL_TEXTO = "descripcion_ticket"

# Rutas relativas al archivo del script, no a donde se ejecuta
RAIZ = Path(__file__).resolve().parents[2]
ARCHIVO_ENTRADA = RAIZ / "datos" / f"{TEMA}-ruido_100000.csv"
DIR_RESULTADOS = RAIZ / "practica5" / "resultados"
ARCHIVO_SALIDA = DIR_RESULTADOS / f"{TEMA}-limpio.csv"
ARCHIVO_LOG = DIR_RESULTADOS / "log_limpieza.json"

def leer_dataset(ruta):
    """Lee el CSV de ruido. Todo como texto salvo las dos numericas."""
    df = pd.read_csv(ruta, sep="|", dtype=str, keep_default_na=True)
    for col in (COL_NUM_1, COL_NUM_2):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def eliminar_duplicados(df):
    """Quita las filas identicas en todas las columnas."""
    n_antes = len(df)
    limpio = df.drop_duplicates().reset_index(drop=True)
    return limpio, {"n_eliminados": n_antes - len(limpio)}


def estandarizar_categorica(df, col):
    """strip + Title: 'CUENTA', '  Cuenta' y 'cuenta' quedan como 'Cuenta'."""
    antes = df[col].copy()
    df[col] = df[col].str.strip().str.title()

    tenia_valor = antes.notna()
    cambiadas = tenia_valor & (antes != df[col])

    problemas = []
    vals = antes[tenia_valor]
    if (vals.str.strip().str.isupper() & (vals.str.strip().str.len() > 0)).any():
        problemas.append("MAYUSCULAS")
    if vals.str.strip().str.islower().any():
        problemas.append("minusculas")
    if (vals != vals.str.strip()).any():
        problemas.append("espacios extra")

    info = {
        "columna": col,
        "n_valores_estandarizados": int(cambiadas.sum()),
        "problemas_corregidos": problemas,
    }
    return df, info



def main():
    df = leer_dataset(ARCHIVO_ENTRADA)
    print("Filas de entrada:", len(df))

    df, info_dup = eliminar_duplicados(df)
    print("Duplicados eliminados:", info_dup["n_eliminados"])

    df, info_cat = estandarizar_categorica(df, COL_CATEGORICA)
    print("Categorica:", info_cat)
    print("Categorias distintas:", df[COL_CATEGORICA].nunique())


if __name__ == "__main__":
    main()

from pathlib import Path
import json
import pandas as pd

# Patrones con raw string r"..." (Semana 8, Semana 9 y requisitos de la P4)
RE_EMAIL = r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"
RE_TELEFONO = r"^\d{2}-\d{4}-\d{4}$"

TEMA = "tickets_soporte"
ARCHIVO_CSV = f"{TEMA}-ruido_100000.csv"
COL_CATEGORICA = "categoria_problema"
COL_NUMERICA_1 = "tiempo_resolucion_hrs"


def cargar_dataset_pipe(ruta_csv):
    df = pd.read_csv(ruta_csv, sep="|")
    if df.shape[1] == 1:
        raise ValueError(
            f"El archivo '{ruta_csv}' se leyó como una sola columna; revisa sep='|'."
        )
    return df


def calcular_faltantes_y_duplicados(df):
    faltantes_serie = df.isna().sum()
    por_columna = {str(col): int(faltantes_serie[col]) for col in df.columns}
    total_faltantes = int(sum(por_columna.values()))
    assert total_faltantes == int(df.isna().sum().sum())

    n_filas_duplicadas = int(df.duplicated().sum())
    porcentaje_duplicadas = (
        round((n_filas_duplicadas / len(df)) * 100, 2) if len(df) > 0 else 0.0
    )

    if "id" in df.columns:
        n_id_duplicados = int(df["id"].duplicated().sum())
        print(
            f"Duplicados: filas_identicas={n_filas_duplicadas} | "
            f"id_repetidos={n_id_duplicados}"
        )
        if n_id_duplicados != n_filas_duplicadas:
            print(
                f"  Hallazgo: {n_id_duplicados - n_filas_duplicadas} filas repiten "
                f"un id existente con datos distintos."
            )
        else:
            print("  Coinciden: cada id repetido es una copia idéntica de la fila.")

    faltantes = {
        "total": total_faltantes,
        "por_columna": por_columna,
    }
    duplicados = {
        "n_filas_duplicadas": n_filas_duplicadas,
        "porcentaje": porcentaje_duplicadas,
    }
    return faltantes, duplicados


def calcular_promedio_por_categoria(df, col_categorica, col_numerica_1):
    valores_num = pd.to_numeric(df[col_numerica_1], errors="coerce")
    resumen = (
        valores_num.groupby(df[col_categorica], dropna=True)
        .agg(n="count", promedio="mean")
        .dropna(subset=["promedio"])
    )

    promedios_por_cat = {
        str(cat): round(float(fila["promedio"]), 2)
        for cat, fila in resumen.iterrows()
    }

    cat_max = resumen["promedio"].idxmax()
    cat_min = resumen["promedio"].idxmin()
    cat_mas_grande = resumen["n"].idxmax()

    print(
        f"Mayor promedio en '{col_categorica}': '{cat_max}' "
        f"(n={int(resumen.loc[cat_max, 'n'])}, "
        f"promedio={round(float(resumen.loc[cat_max, 'promedio']), 2)})"
    )
    print(
        f"Menor promedio en '{col_categorica}': '{cat_min}' "
        f"(n={int(resumen.loc[cat_min, 'n'])}, "
        f"promedio={round(float(resumen.loc[cat_min, 'promedio']), 2)})"
    )
    print(
        f"Grupo más grande: '{cat_mas_grande}' "
        f"(n={int(resumen.loc[cat_mas_grande, 'n'])})"
    )

    return {
        "columna": col_categorica,
        "promedio_numerica_1_por_categoria": promedios_por_cat,
        "categoria_promedio_mas_alto": {
            "valor": str(cat_max),
            "promedio": round(float(resumen.loc[cat_max, "promedio"]), 2),
        },
        "categoria_promedio_mas_bajo": {
            "valor": str(cat_min),
            "promedio": round(float(resumen.loc[cat_min, "promedio"]), 2),
        },
    }


def validar_serie_con_regex(serie, patron):
    no_nulos = serie.dropna().astype(str)
    total_no_nulos = int(len(no_nulos))
    es_valido = no_nulos.str.match(patron, na=False)
    validos = int(es_valido.sum())
    invalidos = total_no_nulos - validos
    assert validos + invalidos == total_no_nulos

    porcentaje_invalidos = (
        round((invalidos / total_no_nulos) * 100, 2) if total_no_nulos > 0 else 0.0
    )
    ejemplos_invalidos = no_nulos[~es_valido].head(5).tolist()

    return {
        "patron_usado": patron,
        "total_no_nulos": total_no_nulos,
        "validos": validos,
        "invalidos": invalidos,
        "porcentaje_invalidos": porcentaje_invalidos,
        "ejemplos_invalidos": ejemplos_invalidos,
    }


def _buscar_clave_numerica(nodo, claves):
    """Busca recursivamente la primera clave de `claves` con valor numérico."""
    if isinstance(nodo, dict):
        for clave, valor in nodo.items():
            if (
                clave in claves
                and isinstance(valor, (int, float))
                and not isinstance(valor, bool)
            ):
                return float(valor)
        for valor in nodo.values():
            encontrado = _buscar_clave_numerica(valor, claves)
            if encontrado is not None:
                return encontrado
    elif isinstance(nodo, list):
        for elemento in nodo:
            encontrado = _buscar_clave_numerica(elemento, claves)
            if encontrado is not None:
                return encontrado
    return None


def obtener_promedio_p2(ruta_p2, col_numerica_1):
    with ruta_p2.open("r", encoding="utf-8") as archivo:
        datos_p2 = json.load(archivo)

    bloque_num_1 = datos_p2.get("estadisticas_numerica_1")
    if isinstance(bloque_num_1, dict) and isinstance(
        bloque_num_1.get("promedio"), (int, float)
    ):
        print("P2: promedio tomado de 'estadisticas_numerica_1.promedio'.")
        return round(float(bloque_num_1["promedio"]), 2)

    claves_especificas = {
        f"promedio_{col_numerica_1}",
        "promedio_numerica_1",
        col_numerica_1,
    }
    promedio_p2 = _buscar_clave_numerica(datos_p2, claves_especificas)
    if promedio_p2 is not None:
        print("P2: promedio tomado de una clave específica de numerica_1.")
        return round(promedio_p2, 2)

    promedio_p2 = _buscar_clave_numerica(datos_p2, {"promedio"})
    if promedio_p2 is None:
        raise KeyError(
            f"No se encontró el promedio de '{col_numerica_1}' en '{ruta_p2}'."
        )
    print(
        "ADVERTENCIA P2: se usó la primera clave genérica 'promedio'; "
        "verifica que corresponda a numerica_1."
    )
    return round(promedio_p2, 2)


def comparar_promedio_con_p2(df, col_numerica_1, ruta_p2):
    columna_original = df[col_numerica_1]
    valores_num = pd.to_numeric(columna_original, errors="coerce")

    n_no_convertibles = int((valores_num.isna() & columna_original.notna()).sum())
    print(
        f"dtype de '{col_numerica_1}' al leer: {columna_original.dtype} | "
        f"no nulos no convertibles a número: {n_no_convertibles}"
    )

    promedio_p4 = round(float(valores_num.mean()), 2)
    promedio_p2 = obtener_promedio_p2(ruta_p2, col_numerica_1)

    diferencia = round(float(promedio_p4 - promedio_p2), 2)

    if diferencia == 0.0:
        nota = (
            f"Revisando {col_numerica_1}, el promedio que se obtuvo en la P4 con pandas "
            f"({promedio_p4}) es igual al que se había calculado en la P2 ({promedio_p2}), "
            f"con una diferencia de {diferencia}. Ambas prácticas aplican el mismo "
            f"criterio al mismo archivo: se ignoran las celdas vacías, se conservan los "
            f"valores negativos y se promedia sobre los valores numéricos válidos. Esto "
            f"confirma que pandas no cambió ningún número, solo la cantidad de código."
        )
    else:
        if n_no_convertibles > 0:
            causa = (
                f"pandas leyó la columna como '{columna_original.dtype}' y hay "
                f"{n_no_convertibles} valores no nulos que no son números; en la P4 "
                f"se descartan al convertir con to_numeric, así que hay que revisar "
                f"cómo se trataron en la P2"
            )
        else:
            causa = (
                "la columna se convirtió completa a numérico en la P4, así que la "
                "causa más probable es que en la P2 se filtraron valores (por ejemplo, "
                "los negativos), lo cual no se debía hacer"
            )
        nota = (
            f"Al comparar {col_numerica_1} entre la P4 con pandas ({promedio_p4}) "
            f"y la P2 ({promedio_p2}) hay una diferencia de {diferencia}. "
            f"Revisando la causa: {causa}."
        )

    return {
        "promedio_numerica_1_p2_python": promedio_p2,
        "promedio_numerica_1_p4_pandas": promedio_p4,
        "diferencia": diferencia,
        "nota": nota,
    }


def main():
    seed = 987
    pareja = "Rivera Vallejo Axel y Hernandez Castañeda Andre Alain"

    raiz_repo = Path(__file__).resolve().parents[2]
    ruta_csv = raiz_repo / "datos" / ARCHIVO_CSV
    ruta_p2 = raiz_repo / "practica2" / "resultados" / "analisis_python.json"
    ruta_salida = raiz_repo / "practica4" / "resultados" / "exploracion.json"
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    df = cargar_dataset_pipe(ruta_csv)
    faltantes, duplicados = calcular_faltantes_y_duplicados(df)
    agrupacion = calcular_promedio_por_categoria(df, COL_CATEGORICA, COL_NUMERICA_1)
    validacion_email = validar_serie_con_regex(df["email"], RE_EMAIL)
    validacion_telefono = validar_serie_con_regex(df["telefono"], RE_TELEFONO)
    comparacion_p2 = comparar_promedio_con_p2(df, COL_NUMERICA_1, ruta_p2)

    resultado = {
        "archivo": ARCHIVO_CSV,
        "pareja": pareja,
        "seed": seed,
        "dimensiones": {
            "filas": int(df.shape[0]),
            "columnas": int(df.shape[1]),
        },
        "valores_faltantes": faltantes,
        "duplicados": duplicados,
        "agrupacion_por_categoria": agrupacion,
        "validacion_email": validacion_email,
        "validacion_telefono": validacion_telefono,
        "comparacion_con_p2": comparacion_p2,
    }

    with ruta_salida.open("w", encoding="utf-8") as archivo_salida:
        json.dump(resultado, archivo_salida, indent=2, ensure_ascii=False)

    print(f"Archivo generado en: {ruta_salida}")


if __name__ == "__main__":
    main()
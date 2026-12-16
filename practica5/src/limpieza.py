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

PATRON_EMAIL = r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"

MESES = {
    "enero": "01", "febrero": "02", "marzo": "03", "abril": "04",
    "mayo": "05", "junio": "06", "julio": "07", "agosto": "08",
    "septiembre": "09", "octubre": "10", "noviembre": "11", "diciembre": "12",
}
PATRON_ESPANOL = re.compile(r"^\s*(\d{1,2})\s+de\s+(\w+)\s+de\s+(\d{4})\s*$", re.IGNORECASE)

# Cada formato de fecha se reconoce con una regex y se convierte con su formato
# explicito. Asi no se le deja a pandas adivinar si "08-12-24" es dia-mes o mes-dia.
FORMATOS_FECHA = [
    # (nombre en la bitacora, regex, formato strptime)
    ("YYYY-MM-DD HH:MM:SS", r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$", "%Y-%m-%d %H:%M:%S"),
    ("DD/MM/YYYY HH:MM", r"^\d{2}/\d{2}/\d{4} \d{2}:\d{2}$", "%d/%m/%Y %H:%M"),
    ("MM-DD-YYYY", r"^\d{2}-\d{2}-\d{4}$", "%m-%d-%Y"),
    ("YYYYMMDD", r"^\d{8}$", "%Y%m%d"),
    ("DD-MM-YY HH:MM:SS", r"^\d{2}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$", "%d-%m-%y %H:%M:%S"),
]

# Patrones de telefono, solo para reportar que formatos se encontraron
FORMATOS_TELEFONO = [
    ("XX-XXXX-XXXX", r"^\d{2}-\d{4}-\d{4}$"),
    ("solo digitos", r"^\d{10}$"),
    ("con espacios", r"^\d{2} \d{4} \d{4}$"),
    ("+52 prefijo", r"^\+52"),
    ("(XX) XXXX-XXXX", r"^\(\d{2}\) \d{4}-\d{4}$"),
]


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


def traducir_fecha_espanol(valor):
    """'15 de septiembre de 2023' -> '2023-09-15 00:00:00'. Lo demas, igual."""
    if not isinstance(valor, str):
        return valor
    m = PATRON_ESPANOL.match(valor)
    if m is None:
        return valor
    dia, mes, anio = m.groups()
    numero = MESES.get(mes.lower())
    if numero is None:
        return valor
    return f"{anio}-{numero}-{dia.zfill(2)} 00:00:00"


def corregir_fechas(df, col="timestamp"):
    """Convierte todos los formatos a 'YYYY-MM-DD HH:MM:SS' (texto)."""
    original = df[col].copy()
    texto = original.str.strip()

    convertida = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")
    encontrados = []

    # Mes en espanol: primero se detecta y traduce, porque to_datetime no lo entiende
    es_espanol = texto.str.match(PATRON_ESPANOL, na=False)
    if es_espanol.any():
        encontrados.append("DD de mes de YYYY")
        traducido = texto[es_espanol].apply(traducir_fecha_espanol)
        convertida[es_espanol] = pd.to_datetime(traducido, format="%Y-%m-%d %H:%M:%S",
                                                errors="coerce")

    for nombre, regex, formato in FORMATOS_FECHA:
        mascara = texto.str.match(regex, na=False)
        if not mascara.any():
            continue
        if nombre != "YYYY-MM-DD HH:MM:SS":
            encontrados.append(nombre)
        convertida[mascara] = pd.to_datetime(texto[mascara], format=formato, errors="coerce")

    # NaT que creamos nosotros: tenian texto y no se pudieron convertir
    nat_creados = int((original.notna() & convertida.isna()).sum())

    df[col] = convertida.dt.strftime("%Y-%m-%d %H:%M:%S")  # NaT -> NaN
    cambiadas = original.notna() & (original != df[col])

    info = {
        "n_fechas_corregidas": int(cambiadas.sum()),
        "formato_destino": "YYYY-MM-DD HH:MM:SS",
        "formatos_encontrados": encontrados,
    }
    # No va en el JSON (no es campo literal), pero se revisa en consola
    print(f"Fechas que no se pudieron convertir (NaT creados): {nat_creados}")
    return df, info


# ---------------------------------------------------------------------------
# Paso 4: telefonos
# ---------------------------------------------------------------------------
def normalizar_telefono(valor):
    """Deja XX-XXXX-XXXX. >10 digitos: ultimos 10. <10: vacio (truncado)."""
    if not isinstance(valor, str):
        return valor
    digitos = re.sub(r"\D", "", valor)
    if len(digitos) < 10:
        return None
    digitos = digitos[-10:]
    return f"{digitos[:2]}-{digitos[2:6]}-{digitos[6:]}"


def corregir_telefonos(df, col="telefono"):
    original = df[col].copy()
    no_nulos = original.dropna()

    encontrados = []
    for nombre, regex in FORMATOS_TELEFONO:
        if no_nulos.str.match(regex).any() and nombre != "XX-XXXX-XXXX":
            encontrados.append(nombre)
    digitos = no_nulos.str.replace(r"\D", "", regex=True)
    if (digitos.str.len() < 10).any():
        encontrados.append("truncado")

    df[col] = original.apply(normalizar_telefono)
    cambiados = original.notna() & (original != df[col])
    info = {
        "n_telefonos_corregidos": int(cambiados.sum()),
        "formato_destino": "XX-XXXX-XXXX",
        "formatos_encontrados": encontrados,
    }
    truncados = int((original.notna() & df[col].isna()).sum())
    print(f"Telefonos truncados que quedaron vacios: {truncados}")
    return df, info


# ---------------------------------------------------------------------------
# Paso 5: emails (se marcan, no se corrigen)
# ---------------------------------------------------------------------------
def marcar_emails(df, col="email"):
    valido = df[col].str.match(PATRON_EMAIL, na=False)
    df["email_valido"] = valido.astype(bool)
    invalidos = int((df[col].notna() & ~valido).sum())
    return df, {"n_emails_invalidos_marcados": invalidos, "columna_agregada": "email_valido"}


# ---------------------------------------------------------------------------
# Paso 6: punto decimal recorrido
# ---------------------------------------------------------------------------
def corregir_punto_decimal(df, col):
    """Valores > media + 5*std (std muestral) se dividen entre 10, a 2 decimales."""
    umbral = df[col].mean() + 5 * df[col].std()
    sospechosos = df[col] > umbral
    df.loc[sospechosos, col] = (df.loc[sospechosos, col] / 10).round(2)
    return df, int(sospechosos.sum())


# ---------------------------------------------------------------------------
# Paso 7: outliers
# ---------------------------------------------------------------------------
def eliminar_outliers(df, col):
    """Elimina filas fuera de media +- 3*std (muestral). Los NaN se conservan."""
    media, desv = df[col].mean(), df[col].std()
    fuera = ((df[col] < media - 3 * desv) | (df[col] > media + 3 * desv)).fillna(False)
    return df.loc[~fuera].reset_index(drop=True), int(fuera.sum())


# ---------------------------------------------------------------------------
# Paso 8: faltantes
# ---------------------------------------------------------------------------
def tratar_faltantes(df, columnas_originales):
    """>3 columnas vacias: se elimina la fila. Mediana en numericas, moda en categorica."""
    vacios_por_fila = df[columnas_originales].isna().sum(axis=1)
    eliminar = vacios_por_fila > 3
    df = df.loc[~eliminar].reset_index(drop=True)

    info = {
        "estrategia": ("eliminar filas con mas de 3 columnas vacias; imputar la mediana "
                       "en las dos numericas y la moda en la categorica"),
        "filas_eliminadas_por_nulos": int(eliminar.sum()),
    }
    for col, clave in ((COL_NUM_1, "valores_imputados_numerica_1"),
                       (COL_NUM_2, "valores_imputados_numerica_2")):
        n = int(df[col].isna().sum())
        df[col] = df[col].fillna(df[col].median())
        info[clave] = n

    n = int(df[COL_CATEGORICA].isna().sum())
    moda = df[COL_CATEGORICA].mode()
    if not moda.empty:
        df[COL_CATEGORICA] = df[COL_CATEGORICA].fillna(moda.iloc[0])
    info["valores_imputados_categorica"] = n
    return df, info


# ---------------------------------------------------------------------------
# Paso 9: agrupacion
# ---------------------------------------------------------------------------
def agrupar_limpios(df):
    prom = df.groupby(COL_CATEGORICA)[COL_NUM_1].mean().round(2).sort_values()
    return {
        "promedio_numerica_1_por_categoria": {k: float(v) for k, v in prom.items()},
        "categoria_promedio_mas_alto": {"valor": prom.index[-1], "promedio": float(prom.iloc[-1])},
        "categoria_promedio_mas_bajo": {"valor": prom.index[0], "promedio": float(prom.iloc[0])},
    }


# ---------------------------------------------------------------------------
def redondear(obj):
    """Redondea a 2 decimales todo float del diccionario (y convierte tipos numpy)."""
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
    df = leer_dataset(ARCHIVO_ENTRADA)
    columnas_originales = list(df.columns)
    filas_entrada = len(df)

    df, info_dup = eliminar_duplicados(df)
    df, info_cat = estandarizar_categorica(df, COL_CATEGORICA)
    df, info_fecha = corregir_fechas(df)
    df, info_tel = corregir_telefonos(df)
    df, info_email = marcar_emails(df)

    df, dec_1 = corregir_punto_decimal(df, COL_NUM_1)
    df, dec_2 = corregir_punto_decimal(df, COL_NUM_2)
    df, out_1 = eliminar_outliers(df, COL_NUM_1)
    df, out_2 = eliminar_outliers(df, COL_NUM_2)

    df, info_nulos = tratar_faltantes(df, columnas_originales)
    agrupacion = agrupar_limpios(df)

    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)
    df.to_csv(ARCHIVO_SALIDA, index=False)

    log = {
        "archivo_entrada": ARCHIVO_ENTRADA.name,
        "archivo_salida": ARCHIVO_SALIDA.name,
        "pareja": PAREJA,
        "seed": SEED,
        "filas_entrada": filas_entrada,
        "filas_salida": len(df),
        "duplicados": info_dup,
        "valores_faltantes": info_nulos,
        "formatos_fecha": info_fecha,
        "formatos_telefono": info_tel,
        "emails": info_email,
        "categorica": info_cat,
        "outliers": {
            "estrategia": ("eliminar valores fuera de +-3 desviaciones estandar despues "
                           "de corregir puntos decimales"),
            "numerica_1": {"n_puntos_decimales_corregidos": dec_1,
                           "n_outliers_eliminados": out_1},
            "numerica_2": {"n_puntos_decimales_corregidos": dec_2,
                           "n_outliers_eliminados": out_2},
        },
        "agrupacion_datos_limpios": agrupacion,
    }
    with open(ARCHIVO_LOG, "w", encoding="utf-8") as f:
        json.dump(redondear(log), f, indent=2, ensure_ascii=False)

    # Verificacion 1: las cuentas cuadran
    eliminadas = (info_dup["n_eliminados"] + out_1 + out_2
                  + info_nulos["filas_eliminadas_por_nulos"])
    assert filas_entrada - eliminadas == len(df), "Se perdieron filas sin registrar"
    print(f"Listo: {filas_entrada} -> {len(df)} filas")
    print(f"  {ARCHIVO_SALIDA}")
    print(f"  {ARCHIVO_LOG}")


if __name__ == "__main__":
    main()

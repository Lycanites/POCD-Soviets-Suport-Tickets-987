"""
Practica 5 - Limpieza integral del dataset tickets_soporte.

Lee  datos/tickets_soporte-ruido_100000.csv  (separado por '|', nunca se modifica)
y escribe en practica5/resultados/:
    - tickets_soporte-limpio.csv   (separado por coma, sin indice)
    - log_limpieza.json            (bitacora de cada paso)

El orden de los pasos es el del enunciado y NO es intercambiable:
    1 duplicados -> 2 categorica -> 3 fechas -> 4 telefonos -> 5 emails
    -> 6 punto decimal -> 7 outliers -> 8 faltantes -> 9 agrupacion
"""

import json
import re
from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------------------
# Configuracion del equipo
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# Paso 0: lectura
# ---------------------------------------------------------------------------
def leer_dataset(ruta):
    """Lee el CSV de ruido. Todo como texto salvo las dos numericas."""
    df = pd.read_csv(ruta, sep="|", dtype=str, keep_default_na=True)
    for col in (COL_NUM_1, COL_NUM_2):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


# ---------------------------------------------------------------------------
# Paso 1: duplicados
# ---------------------------------------------------------------------------
def eliminar_duplicados(df):
    """Quita las filas identicas en todas las columnas."""
    n_antes = len(df)
    limpio = df.drop_duplicates().reset_index(drop=True)
    return limpio, {"n_eliminados": n_antes - len(limpio)}


# ---------------------------------------------------------------------------
# Paso 2: categorica
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# Paso 3: fechas
# ---------------------------------------------------------------------------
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
def main():
    df = leer_dataset(ARCHIVO_ENTRADA)
    print("Filas de entrada:", len(df))

    df, info_dup = eliminar_duplicados(df)
    df, info_cat = estandarizar_categorica(df, COL_CATEGORICA)
    df, info_fecha = corregir_fechas(df)
    df, info_tel = corregir_telefonos(df)
    df, info_email = marcar_emails(df)

    df, dec_1 = corregir_punto_decimal(df, COL_NUM_1)
    df, dec_2 = corregir_punto_decimal(df, COL_NUM_2)
    df, out_1 = eliminar_outliers(df, COL_NUM_1)
    df, out_2 = eliminar_outliers(df, COL_NUM_2)

    print("Puntos decimales corregidos:", dec_1, dec_2)
    print("Outliers eliminados:", out_1, out_2)
    print("Filas restantes:", len(df))


if __name__ == "__main__":
    main()

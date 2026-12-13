"""
Armas y homicidios en el mundo
Proyecto final · Programación para Ciencia de Datos · ESCOM-IPN

Pregunta: ¿los países con más armas tienen más homicidios?

Uso (desde la raíz del repositorio):
    python proyecto/src/main.py
"""
from pathlib import Path

import pandas as pd
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="UTF-8")


pd.set_option("display.max_columns", 30)
pd.set_option("display.width", 140)

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
RESULTADOS = BASE / "resultados"
FIGURAS = RESULTADOS / "figuras"
FIGURAS.mkdir(parents=True, exist_ok=True)


def titulo_seccion(texto):
    """Imprime un encabezado para separar las secciones en la consola."""
    print("\n" + "=" * 80)
    print(texto)
    print("=" * 80)


def cargar_datos():
    """Lee los cuatro CSV y muestra su tamaño y los valores faltantes del panel."""
    titulo_seccion("1. CARGA DE DATOS")
    armas = pd.read_csv(DATOS / "civilian_firearms_2017.csv")
    perfil = pd.read_csv(DATOS / "country_gun_profile.csv")
    panel = pd.read_csv(DATOS / "firearm_homicides_country_year.csv")
    europa = pd.read_csv(DATOS / "homicide_long_run_western_europe.csv")
    for nombre, df in [("armas", armas), ("perfil", perfil), ("panel", panel), ("europa", europa)]:
        print(f"{nombre:8s} {df.shape[0]:>5,} filas × {df.shape[1]:>2} columnas")
    faltantes = (panel.isna().mean() * 100).round(1).sort_values(ascending=False)
    print("\n% de valores faltantes por columna en el panel país-año:")
    print(faltantes[faltantes > 0].to_string())
    return armas, perfil, panel, europa

def revisar_calidad(armas, perfil, panel, europa):
    """Revisa cómo se unen las tablas, duplicados y rangos. Devuelve la bitácora de limpieza."""
    titulo_seccion("2. LIMPIEZA: REVISIÓN DE CALIDAD")
    bitacora = {"fuentes": {}, "pasos": []}
    for nombre, df in [("civilian_firearms_2017", armas), ("country_gun_profile", perfil),
                       ("firearm_homicides_country_year", panel), ("homicide_long_run_western_europe", europa)]:
        bitacora["fuentes"][nombre] = {"filas": int(len(df)), "columnas": int(df.shape[1])}

    # Los nombres de los países no coinciden entre tablas: por eso se une por el código iso3
    cruce = armas[["iso3", "location"]].merge(perfil[["iso3", "country"]], on="iso3", how="outer", indicator=True)
    distintos = cruce[(cruce["_merge"] == "both") & (cruce["location"] != cruce["country"])]
    print(f"Países en ambas tablas con nombre distinto: {len(distintos)}")
    print(distintos[["iso3", "location", "country"]].head(8).to_string(index=False))

    # Territorios que solo aparecen en una de las dos tablas
    solo_armas = cruce[cruce["_merge"] == "left_only"]["location"].tolist()
    solo_perfil = cruce[cruce["_merge"] == "right_only"]["country"].tolist()
    print("\nSolo en la tabla de armas:", solo_armas)
    print("Solo en el perfil:", solo_perfil)
    bitacora["pasos"].append({
        "paso": "union_por_iso3", "nombres_distintos_en_ambas_tablas": int(len(distintos)),
        "solo_en_armas": solo_armas, "solo_en_perfil": solo_perfil,
    })

    # Duplicados y valores fuera de rango
    dup_panel = int(panel.duplicated(subset=["iso3", "year"]).sum())
    dup_perfil = int(perfil.duplicated(subset=["iso3"]).sum())
    fuera_de_rango = {
        "tasas_negativas": int((panel[["homicide_rate", "firearm_homicide_rate"]] < 0).sum().sum()),
        "porcentaje_con_arma_fuera_0_100": int((~panel["firearm_share_of_homicides_pct"].dropna().between(0, 100)).sum()),
        "anios_fuera_2000_2024": int((~panel["year"].between(2000, 2024)).sum()),
    }
    print(f"\nDuplicados país-año en el panel: {dup_panel}")
    print(f"Duplicados de país en el perfil: {dup_perfil}")
    print("Valores fuera de rango:", fuera_de_rango)
    bitacora["pasos"].append({"paso": "duplicados_y_rangos", "duplicados_panel": dup_panel,
                              "duplicados_perfil": dup_perfil, **fuera_de_rango})
    return bitacora

def main():
    print("Armas y homicidios en el mundo")
    print(f"Datos en: {DATOS}")
    armas, perfil, panel, europa = cargar_datos()
    bitacora = revisar_calidad(armas, perfil, panel, europa)


if __name__ == "__main__":
    main()

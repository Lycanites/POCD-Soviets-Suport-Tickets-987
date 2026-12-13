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


def main():
    print("Armas y homicidios en el mundo")
    print(f"Datos en: {DATOS}")
    armas, perfil, panel, europa = cargar_datos()


if __name__ == "__main__":
    main()

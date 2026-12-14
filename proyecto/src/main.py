"""
Armas y homicidios en el mundo
Proyecto final · Programación para Ciencia de Datos · ESCOM-IPN

Pregunta: ¿los países con más armas tienen más homicidios?

Uso (desde la raíz del repositorio):
    python proyecto/src/main.py
"""



import sys
import json
import warnings
import logging
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter, MultipleLocator

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="UTF-8")

warnings.filterwarnings("ignore")
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

MOSTRAR = "--sin-ventanas" not in sys.argv   # python main.py --sin-ventanas → no abre ventanas

FONDO, TEXTO, TEXTO2, REJILLA = "#141414", "#efefef", "#9c9c9c", "#2e2e2e"
NARANJA, AZUL, AQUA, AMARILLO, GRIS = "#e76624", "#338ced", "#00a888", "#d28e05", "#6a6a6a"

REGION_ES = {
    "Latin America & Caribbean": "Latinoamérica y Caribe",
"Sub-Saharan Africa": "África subsahariana",
"North America": "Norteamérica",
"South Asia": "Asia del Sur",
"East Asia & Pacific": "Asia Oriental y Pacífico",
"Middle East, North Africa, Afghanistan & Pakistan": "Medio Oriente y N. África",
"Europe & Central Asia": "Europa y Asia Central",
}

LOG_FMT = FuncFormatter(lambda v, _: f"{10 ** v:g}") # ejes guardados en log10 → etiquetas en valores reales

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

def construir_tabla_paises(perfil, panel, bitacora):
    """Une el perfil con los promedios del panel: una fila por país. Guarda la bitácora en JSON."""
    titulo_seccion("3. LIMPIEZA: TABLA POR PAÍS")
    promedios = panel.groupby("iso3").agg(
        tasa_homicidio=("homicide_rate", "mean"),
        tasa_arma=("firearm_homicide_rate", "mean"),
        pct_con_arma=("firearm_share_of_homicides_pct", "mean"),
        gini=("gini_index", "mean"),
        pib_pc=("gdp_per_capita_usd", "mean"),
        desempleo=("unemployment_pct", "mean"),
        urbana_pct=("urban_population_pct", "mean"),
        anios_con_dato=("homicide_rate", "count"),
    )
    paises = perfil[["iso3", "country", "region", "income_group", "firearms_per_100_people",
            "avg_2013_2022_firearm_homicide_rate", "latest_homicide_rate", "population_2017"]].merge(
        promedios, on="iso3", how="left")
    paises["region_es"] = paises["region"].map(REGION_ES)
    paises["grupo"] = np.where(paises["region"] == "Latin America & Caribbean", "Latinoamérica y Caribe",
    np.where(paises["region"] == "Europe & Central Asia", "Europa y Asia Central", "Resto del mundo"))
    bitacora["pasos"].append({"paso": "tabla_por_pais", "filas_entrada_panel": int(len(panel)),
            "filas_salida": int(len(paises)),
            "paises_con_tasa_homicidio": int(paises["tasa_homicidio"].notna().sum())})
    bitacora["filas_salida"] = int(len(paises))
    with open(RESULTADOS / "log_limpieza.json", "w", encoding="utf-8") as f:
        json.dump(bitacora, f, ensure_ascii=False, indent=2)
    print(f"Tabla por país: {paises.shape[0]} filas × {paises.shape[1]} columnas")
    print("Bitácora guardada en resultados/log_limpieza.json")
    return paises

def configurar_estilo():
    """Tema oscuro común para todas las gráficas de Seaborn y Matplotlib."""
    sns.set_theme(style="darkgrid", rc={
        "figure.facecolor": FONDO, "axes.facecolor": FONDO, "savefig.facecolor": FONDO,
        "axes.edgecolor": REJILLA, "grid.color": REJILLA, "grid.alpha": 0.9,
        "text.color": TEXTO, "axes.labelcolor": TEXTO2, "axes.titlecolor": TEXTO,
        "xtick.color": TEXTO2, "ytick.color": TEXTO2, "legend.frameon": False,
        "axes.titlesize": 14, "axes.titleweight": "bold", "axes.labelsize": 11,
        "font.family": ["Fira Sans", "DejaVu Sans"],
    })

def guardar_y_mostrar(fig, nombre):
    """Guarda la figura (dpi=150, bbox_inches='tight') y después la abre en una ventana."""
    ruta = FIGURAS / f"{nombre}.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight")   # siempre guardar ANTES de plt.show()
    print(f"  Figura guardada: {ruta.name} ({ruta.stat().st_size / 1024:.0f} KB)")
    if MOSTRAR:
        plt.show()
    plt.close(fig)

def eje_log(eje):
    """Marcas en potencias de 10 (0.01, 0.1, 1, 10...) para ejes que guardan log10."""
    eje.set_major_locator(MultipleLocator(1))
    eje.set_major_formatter(LOG_FMT)
    
def estadistica_descriptiva(paises):
    """Media, mediana y sesgo de la tasa de homicidio, con histograma normal y en escala log."""
    titulo_seccion("4. ESTADÍSTICA DESCRIPTIVA: EL PAÍS PROMEDIO NO EXISTE")
    tasa = paises["tasa_homicidio"].dropna()
    resumen = pd.Series({
    "países": len(tasa), "media": tasa.mean(), "mediana": tasa.median(),
    "desviación estándar": tasa.std(), "mínimo": tasa.min(), "máximo": tasa.max(),
    "sesgo": tasa.skew(), "sesgo en log10": np.log10(tasa[tasa > 0]).skew(),
    }).round(2)
    print(resumen.to_string())
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    sns.histplot(tasa, bins=40, color=NARANJA, edgecolor=FONDO, ax=axes[0])
    axes[0].axvline(tasa.mean(), color=TEXTO, ls="--", lw=1.5, label=f"media {tasa.mean():.1f}")
    axes[0].axvline(tasa.median(), color=AZUL, lw=2, label=f"mediana {tasa.median():.1f}")
    axes[0].set(title="Escala normal: sesgada a la derecha",
    xlabel="Homicidios por 100 mil hab. (promedio del país)", ylabel="Número de países")
    axes[0].legend()
    sns.histplot(np.log10(tasa[tasa > 0]), bins=30, color=NARANJA, edgecolor=FONDO, ax=axes[1])
    axes[1].axvline(np.log10(tasa.median()), color=AZUL, lw=2, label=f"mediana {tasa.median():.1f}")
    eje_log(axes[1].xaxis)
    axes[1].set(title="Escala log: casi simétrica", xlabel="Homicidios por 100 mil hab. (escala log)",
    ylabel="Número de países")
    axes[1].legend()
    fig.suptitle("La tasa de homicidio está muy sesgada: la media duplica a la mediana",
    fontsize=16, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout()
    guardar_y_mostrar(fig, "01_distribucion_tasa")

def atipicos_por_iqr(paises):
    """Compara los atípicos por IQR calculados con todo el mundo contra los calculados por región."""
    titulo_seccion("5. OUTLIERS POR IQR: LA TRAMPA DE LA MEZCLA")
    ult = paises.dropna(subset=["latest_homicide_rate"]).copy()
    q1, q3 = ult["latest_homicide_rate"].quantile([0.25, 0.75])
    lim_global = q3 + 1.5 * (q3 - q1)
    atipicos_global = ult[ult["latest_homicide_rate"] > lim_global]
    pct_latam = (atipicos_global["region"] == "Latin America & Caribbean").mean() * 100
    print(f"Límite superior global: {lim_global:.2f}")
    print(f"Atípicos globales: {len(atipicos_global)} de {len(ult)} países; {pct_latam:.0f}% son latinoamericanos")

    def atipicos_region(g):
        a, b = g["latest_homicide_rate"].quantile([0.25, 0.75])
        return int((g["latest_homicide_rate"] > b + 1.5 * (b - a)).sum())

    por_region = ult.groupby("region_es").apply(atipicos_region)
    print(f"Atípicos si el IQR se calcula dentro de cada región: {por_region.sum()}")
    print(por_region.to_string())

    orden = ult.groupby("region_es")["latest_homicide_rate"].median().sort_values(ascending=False).index
    ult["es_latam"] = np.where(ult["region"] == "Latin America & Caribbean", "Latinoamérica y Caribe", "Otras regiones")
    ult["log_tasa"] = np.log10(ult["latest_homicide_rate"].clip(lower=0.05))

    fig, ax = plt.subplots(figsize=(13, 7))
    sns.boxenplot(data=ult, y="region_es", x="log_tasa", order=orden, hue="es_latam",
                  palette={"Latinoamérica y Caribe": NARANJA, "Otras regiones": GRIS}, ax=ax, legend=False)
    sns.stripplot(data=ult, y="region_es", x="log_tasa", order=orden, color=TEXTO, size=3.5, alpha=0.6, ax=ax)
    ax.axvline(np.log10(lim_global), color=TEXTO, ls="--", lw=1.4)
    ax.text(np.log10(lim_global) + 0.03, 6.35, f"límite IQR global = {lim_global:.1f}", color=TEXTO, fontsize=10)
    eje_log(ax.xaxis)
    ax.set(title=f"El IQR global marca {len(atipicos_global)} países como atípicos; el {pct_latam:.0f}% son latinoamericanos",
           xlabel="Homicidios por 100 mil hab. (último año disponible, escala log)", ylabel="")
    guardar_y_mostrar(fig, "02_outliers_por_region")
    return ult, por_region


def main():
    configurar_estilo()
    print("Armas y homicidios en el mundo")
    print(f"Datos en: {DATOS}")
    armas, perfil, panel, europa = cargar_datos()
    bitacora = revisar_calidad(armas, perfil, panel, europa)
    paises = construir_tabla_paises(perfil, panel, bitacora)
    estadistica_descriptiva(paises)
    ult, por_region = atipicos_por_iqr(paises)


if __name__ == "__main__":
    main()
    

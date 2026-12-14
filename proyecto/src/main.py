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
PALETA_GRUPOS = {"Latinoamérica y Caribe": NARANJA, "Europa y Asia Central": AZUL, "Resto del mundo": GRIS}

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


def correlacion_armas(paises):
    """Hallazgo 1: correlación entre armas y homicidios por arma, y entre violencia y % con arma."""
    titulo_seccion("6. HALLAZGO 1: LAS ARMAS NO PREDICEN LA VIOLENCIA, PERO LA VIOLENCIA USA ARMAS")
    x, y = "firearms_per_100_people", "avg_2013_2022_firearm_homicide_rate"
    h1 = paises.dropna(subset=[x, y]).copy()
    r_spearman = h1[[x, y]].corr("spearman").iloc[0, 1]
    r_pearson = h1[[x, y]].corr().iloc[0, 1]
    sin_usa = h1[h1["iso3"] != "USA"]
    h1b = paises.dropna(subset=["tasa_homicidio", "pct_con_arma"]).copy()
    r_share = h1b[["tasa_homicidio", "pct_con_arma"]].corr("spearman").iloc[0, 1]
    tabla = pd.DataFrame({
    "relación": ["armas vs. homicidio por arma", "armas vs. homicidio por arma (sin EE. UU.)",
    "tasa de homicidio vs. % con arma"],
    "n países": [len(h1), len(sin_usa), len(h1b)],
    "Pearson": [round(r_pearson, 2), round(sin_usa[[x, y]].corr().iloc[0, 1], 2),
    round(h1b[["tasa_homicidio", "pct_con_arma"]].corr().iloc[0, 1], 2)],
    "Spearman": [round(r_spearman, 2), round(sin_usa[[x, y]].corr("spearman").iloc[0, 1], 2), round(r_share, 2)],
    })
    print(tabla.to_string(index=False))
    h1["log_armas"] = np.log10(h1[x])
    h1["log_tasa_arma"] = np.log10(h1[y].clip(lower=0.003))
    h1b["log_tasa"] = np.log10(h1b["tasa_homicidio"].clip(lower=0.05))
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    sns.regplot(data=h1, x="log_armas", y="log_tasa_arma", scatter=False, color=TEXTO2, ax=axes[0],
    line_kws={"lw": 1.5, "ls": "--"})
    sns.scatterplot(data=h1, x="log_armas", y="log_tasa_arma", hue="grupo", palette=PALETA_GRUPOS, s=70,
    edgecolor=FONDO, ax=axes[0])
    usa = h1[h1["iso3"] == "USA"].iloc[0]
    axes[0].annotate("EE. UU.", (usa["log_armas"], usa["log_tasa_arma"]), xytext=(-55, 12),
    textcoords="offset points", color=TEXTO)
    eje_log(axes[0].xaxis)
    eje_log(axes[0].yaxis)
    axes[0].set(title=f"Armas vs. homicidios por arma: ρ = {r_spearman:.2f}",
    xlabel="Armas civiles por cada 100 hab. (2017, escala log)",
    ylabel="Homicidios por arma por 100 mil hab. (escala log)")
    axes[0].legend(title="")
    sns.regplot(data=h1b, x="log_tasa", y="pct_con_arma", scatter=False, color=TEXTO2, ax=axes[1],
    line_kws={"lw": 1.5, "ls": "--"})
    sns.scatterplot(data=h1b, x="log_tasa", y="pct_con_arma", hue="grupo", palette=PALETA_GRUPOS, s=70,
    edgecolor=FONDO, ax=axes[1], legend=False)
    eje_log(axes[1].xaxis)
    axes[1].set(title=f"Violencia vs. uso de armas: ρ = {r_share:.2f}", ylim=(0, 100),
    xlabel="Homicidios por 100 mil hab. (promedio del país, escala log)",
    ylabel="% de homicidios cometidos con arma")
    fig.suptitle("Las armas no predicen la violencia, pero donde hay violencia, las armas son el medio",
    fontsize=16, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout()
    guardar_y_mostrar(fig, "03_hallazgo1_armas")
    return h1, h1b, r_spearman, r_pearson, r_share

def armas_por_region(h1):
    """Revisa si la relación armas-homicidios aparece dentro de cada región (al menos 8 países)."""
    titulo_seccion("7. HALLAZGO 1: ¿Y DENTRO DE CADA REGIÓN?")
    x, y = "firearms_per_100_people", "avg_2013_2022_firearm_homicide_rate"
    conteo = h1["region_es"].value_counts()
    reg_ok = conteo[conteo >= 8].index
    por_reg = (h1[h1["region_es"].isin(reg_ok)].groupby("region_es")[[x, y]]
               .apply(lambda g: pd.Series({"n": len(g), "spearman": round(g.corr("spearman").iloc[0, 1], 2)})))
    print(por_reg.to_string())

    g = sns.lmplot(data=h1[h1["region_es"].isin(reg_ok)], x="log_armas", y="log_tasa_arma", col="region_es",
                   col_wrap=2, height=4.2, aspect=1.5, scatter_kws={"s": 45, "color": NARANJA, "alpha": 0.85},
                   line_kws={"color": TEXTO, "lw": 1.5}, facet_kws={"sharex": True, "sharey": True})
    for ax in g.axes.flat:
        eje_log(ax.xaxis)
        eje_log(ax.yaxis)
        ax.set_ylim(-2.8, 2.0)
    g.set_titles("{col_name}")
    g.set_axis_labels("Armas por cada 100 hab. (log)", "Homicidios por arma (log)")
    g.figure.suptitle("Dentro de Europa y de Latinoamérica tampoco aparece una relación clara",
                      fontsize=16, fontweight="bold", x=0.02, ha="left", y=1.03)
    guardar_y_mostrar(g.figure, "04_armas_por_region")
    
def desigualdad_pairplot(paises):
    """Hallazgo 2: Pearson contra Spearman para Gini y PIB, y pairplot de las variables clave."""
    titulo_seccion("8. HALLAZGO 2: LA DESIGUALDAD ACOMPAÑA A LA VIOLENCIA")
    socio = paises.dropna(subset=["tasa_homicidio", "gini", "pib_pc"])
    comparacion = pd.DataFrame({
    "variable": ["Gini (desigualdad)", "PIB per cápita"],
    "Pearson": [socio[["tasa_homicidio", "gini"]].corr().iloc[0, 1],
    socio[["tasa_homicidio", "pib_pc"]].corr().iloc[0, 1]],
    "Spearman": [socio[["tasa_homicidio", "gini"]].corr("spearman").iloc[0, 1],
    socio[["tasa_homicidio", "pib_pc"]].corr("spearman").iloc[0, 1]],
    }).round(2)
    print(f"n = {len(socio)} países")
    print(comparacion.to_string(index=False))
    pp = paises.dropna(subset=["tasa_homicidio", "gini", "pib_pc", "firearms_per_100_people"]).copy()
    pp = pp[pp["tasa_homicidio"] > 0]
    pp["Homicidios (log10)"] = np.log10(pp["tasa_homicidio"])
    pp["Gini"] = pp["gini"]
    pp["PIB per cápita (log10)"] = np.log10(pp["pib_pc"])
    pp["Armas por 100 hab. (log10)"] = np.log10(pp["firearms_per_100_people"].clip(lower=0.05))
    g = sns.pairplot(pp, vars=["Homicidios (log10)", "Gini", "PIB per cápita (log10)", "Armas por 100 hab. (log10)"],
    hue="grupo", palette=PALETA_GRUPOS, corner=True, height=2.8,
    plot_kws={"s": 38, "edgecolor": FONDO, "alpha": 0.85}, diag_kws={"fill": True, "alpha": 0.35})
    g.figure.suptitle(f"La desigualdad separa a los países; las armas no ({len(pp)} países)",
    fontsize=16, fontweight="bold", x=0.02, ha="left", y=1.02)
    sns.move_legend(g, "upper right", bbox_to_anchor=(0.92, 0.92), title="")
    guardar_y_mostrar(g.figure, "05_pairplot")
    return socio, comparacion

def mapa_calor_correlaciones(paises):
    """Mapa de calor (clustermap) con la correlación de Spearman entre 8 indicadores."""
    titulo_seccion("9. MAPA DE CALOR DE CORRELACIONES")
    indicadores = paises.rename(columns={
    "tasa_homicidio": "Tasa de homicidio", "tasa_arma": "Homicidio por arma", "pct_con_arma": "% con arma",
    "firearms_per_100_people": "Armas por 100 hab.", "gini": "Desigualdad (Gini)", "pib_pc": "PIB per cápita",
    "desempleo": "Desempleo", "urbana_pct": "Población urbana"})[
    ["Tasa de homicidio", "Homicidio por arma", "% con arma", "Armas por 100 hab.", "Desigualdad (Gini)",
    "PIB per cápita", "Desempleo", "Población urbana"]]
    corr = indicadores.corr("spearman")
    print("Correlaciones de Spearman con la tasa de homicidio:")
    print(corr["Tasa de homicidio"].drop("Tasa de homicidio").round(2).sort_values(ascending=False).to_string())
    cmap = sns.diverging_palette(250, 22, s=85, l=55, center="dark", as_cmap=True)
    g = sns.clustermap(corr, cmap=cmap, vmin=-1, vmax=1, annot=True, fmt=".2f", figsize=(11, 10),
    linewidths=1.5, linecolor=FONDO, annot_kws={"size": 10}, cbar_pos=(0.02, 0.8, 0.03, 0.15),
    dendrogram_ratio=0.12)
    g.figure.suptitle("Mapa de calor de correlaciones (Spearman)", fontsize=16, fontweight="bold", y=1.02)
    g.ax_heatmap.set(xlabel="", ylabel="")
    guardar_y_mostrar(g.figure, "06_clustermap_correlaciones")

def brecha_por_sexo(panel):
    """Mediana de la tasa de víctimas de hombres y de mujeres por región (2013-2022)."""
    titulo_seccion("10. HALLAZGO 3: BRECHA POR SEXO")
    sexo = panel[(panel["year"] >= 2013) & (panel["year"] <= 2022)].dropna(
    subset=["female_homicide_rate", "male_homicide_rate"])
    tasas_sexo = sexo.groupby("region")[["male_homicide_rate", "female_homicide_rate"]].median()
    tasas_sexo["hombres por cada mujer"] = tasas_sexo["male_homicide_rate"] / tasas_sexo["female_homicide_rate"]
    tasas_sexo.index = tasas_sexo.index.map(REGION_ES)
    razon_global = (sexo["male_homicide_rate"] / sexo["female_homicide_rate"].replace(0, np.nan)).median()
    print(f"Global: la tasa masculina es {razon_global:.1f} veces la femenina (mediana país-año)")
    print(tasas_sexo.round(2).sort_values("hombres por cada mujer", ascending=False).to_string())
    return tasas_sexo

def violencia_de_pareja(panel, tasas_sexo):
    """Qué parte de los homicidios de cada sexo cometió la pareja; figura con las dos medidas."""
    titulo_seccion("11. HALLAZGO 3: VIOLENCIA DE PAREJA")
    ipv = panel.dropna(subset=["ipv_female_victim_rate", "female_homicide_rate", "ipv_male_victim_rate",
                               "male_homicide_rate"])
    ipv = ipv[(ipv["female_homicide_rate"] > 0) & (ipv["male_homicide_rate"] > 0)].copy()
    ipv["Mujeres"] = ipv["ipv_female_victim_rate"] / ipv["female_homicide_rate"] * 100
    ipv["Hombres"] = ipv["ipv_male_victim_rate"] / ipv["male_homicide_rate"] * 100
    print(f"{len(ipv)} observaciones país-año de {ipv['iso3'].nunique()} países")
    print(f"Mediana: {ipv['Mujeres'].median():.1f}% de las mujeres asesinadas vs. "
          f"{ipv['Hombres'].median():.1f}% de los hombres, por su pareja")
    ipv_largo = ipv.melt(id_vars=["iso3", "region"], value_vars=["Mujeres", "Hombres"],
                         var_name="Víctimas", value_name="% por pareja")
    ipv_largo["region_es"] = ipv_largo["region"].map(REGION_ES)

    fig, axes = plt.subplots(1, 2, figsize=(17, 7), gridspec_kw={"width_ratios": [1, 1.15]})
    ts = tasas_sexo.sort_values("male_homicide_rate", ascending=False)
    largo = ts[["male_homicide_rate", "female_homicide_rate"]].rename(
        columns={"male_homicide_rate": "Hombres", "female_homicide_rate": "Mujeres"}).reset_index().melt(
        id_vars="region", var_name="Víctimas", value_name="tasa")
    sns.barplot(data=largo, y="region", x="tasa", hue="Víctimas", palette={"Hombres": AZUL, "Mujeres": AQUA}, ax=axes[0])
    for i, (_, fila) in enumerate(ts.iterrows()):
        axes[0].text(fila["male_homicide_rate"] + 0.4, i - 0.2, f"{fila['hombres por cada mujer']:.1f}×",
                     va="center", color=TEXTO, fontsize=10)
    axes[0].set(title="Víctimas por 100 mil hab. (mediana 2013–2022)", xlabel="Homicidios por 100 mil hab.", ylabel="")
    axes[0].legend(title="")

    orden_ipv = (ipv_largo[ipv_largo["Víctimas"] == "Mujeres"].groupby("region_es")["% por pareja"]
                 .median().sort_values(ascending=False).index)
    sns.barplot(data=ipv_largo, y="region_es", x="% por pareja", hue="Víctimas", order=orden_ipv, estimator="median",
                errorbar=None, palette={"Hombres": AZUL, "Mujeres": AQUA}, ax=axes[1])
    axes[1].axvline(ipv["Mujeres"].median(), color=TEXTO, ls="--", lw=1.2)
    axes[1].text(ipv["Mujeres"].median() + 0.8, len(orden_ipv) - 0.55,
                 f"mediana mujeres: {ipv['Mujeres'].median():.0f}%", color=TEXTO, fontsize=10)
    axes[1].set(title="% de los homicidios cometidos por la pareja (mediana)", xlabel="% de las víctimas de cada sexo",
                ylabel="")
    axes[1].legend(title="", loc="lower right")
    fig.suptitle("Los hombres mueren más; a las mujeres las mata su pareja",
                 fontsize=16, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout()
    guardar_y_mostrar(fig, "07_hallazgo3_sexo_pareja")
    return ipv

def volumen_contra_tasa(panel, paises):
    """En 2019: los países con más homicidios contra los de tasa más alta."""
    titulo_seccion("12. VOLUMEN CONTRA TASA (2019)")
    a2019 = panel[panel["year"] == 2019].dropna(subset=["homicides", "homicide_rate"]).copy()
    print("Más homicidios (volumen):")
    print(a2019.nlargest(5, "homicides")[["country", "homicides", "homicide_rate"]].to_string(index=False))
    print("\nTasa más alta:")
    print(a2019.nlargest(5, "homicide_rate")[["country", "homicides", "homicide_rate"]].to_string(index=False))
    
    a2019["grupo"] = a2019["iso3"].map(paises.set_index("iso3")["grupo"])
    fig, ax = plt.subplots(figsize=(13, 7))
    sns.scatterplot(data=a2019, x="population", y="homicide_rate", size="homicides", sizes=(15, 900), hue="grupo",
            palette=PALETA_GRUPOS, alpha=0.8, edgecolor=FONDO, ax=ax)
    ax.set(xscale="log", yscale="log",
        title="2019: India tiene muchos homicidios por su tamaño; Jamaica, la tasa más alta",
        xlabel="Población (escala log)", ylabel="Homicidios por 100 mil hab. (escala log)")
    nombres = {"Brazil": "Brasil", "Mexico": "México", "United States": "EE. UU.", "South Africa": "Sudáfrica"}
    for pais, dx, dy in [("India", -10, -40), ("Jamaica", -80, 2), ("Brazil", 40, -30), ("Nigeria", 45, 10),
            ("Mexico", -30, 38), ("South Africa", -95, 22), ("United States", 25, -18)]:
        f = a2019[a2019["country"] == pais].iloc[0]
        ax.annotate(nombres.get(pais, pais), (f["population"], f["homicide_rate"]), xytext=(dx, dy),
            textcoords="offset points", color=TEXTO, fontsize=11,
            arrowprops={"arrowstyle": "-", "color": TEXTO2, "lw": 0.8})
    h, l = ax.get_legend_handles_labels()
    ax.legend(h[1:4], l[1:4], title="", loc="lower left")
    guardar_y_mostrar(fig, "08_volumen_vs_tasa")

def tendencias_latam(panel):
    """Seis países latinoamericanos: tasa total y tasa con arma de fuego, 2000-2023."""
    titulo_seccion("13. TENDENCIAS EN LATINOAMÉRICA")
    sel = {"Ecuador": "Ecuador", "El Salvador": "El Salvador", "Honduras": "Honduras",
           "Mexico": "México", "Colombia": "Colombia", "Brazil": "Brasil"}
    tend = panel[panel["country"].isin(sel)].copy()
    tend["país"] = tend["country"].map(sel)
    tend = tend.melt(id_vars=["país", "year"], value_vars=["homicide_rate", "firearm_homicide_rate"],
                     var_name="medida", value_name="tasa").dropna()
    tend["medida"] = tend["medida"].map({"homicide_rate": "Total", "firearm_homicide_rate": "Con arma de fuego"})

    ecu = panel[panel["country"] == "Ecuador"].set_index("year")
    slv = panel[panel["country"] == "El Salvador"].set_index("year")
    print("Ecuador, tasa:", ecu.loc[[2016, 2023], "homicide_rate"].round(1).to_dict())
    print("Ecuador, % con arma:", ecu.loc[[2016, 2022], "firearm_share_of_homicides_pct"].round(1).to_dict())
    print("El Salvador, tasa:", slv.loc[[2015, 2022], "homicide_rate"].round(1).to_dict())

    g = sns.relplot(data=tend, x="year", y="tasa", hue="medida", col="país", col_wrap=3, kind="line", height=3.6,
                    aspect=1.4, palette={"Total": NARANJA, "Con arma de fuego": AZUL}, linewidth=2.4,
                    col_order=["Ecuador", "El Salvador", "Honduras", "México", "Colombia", "Brasil"])
    g.set_titles("{col_name}")
    g.set_axis_labels("Año", "Homicidios por 100 mil hab.")
    sns.move_legend(g, "upper right", bbox_to_anchor=(0.98, 1.04), title="", ncol=2)
    g.figure.suptitle("Ecuador se dispara y El Salvador se desploma; la mayor parte es violencia armada",
                      fontsize=16, fontweight="bold", x=0.02, ha="left", y=1.05)
    guardar_y_mostrar(g.figure, "09_tendencias_latam")
    
def europa_largo_plazo(europa):
    """Tasa de homicidio en cuatro países de Europa occidental, 1250-2023, en escala log."""
    titulo_seccion("14. EUROPA EN 700 AÑOS")
    eu = europa[europa["country"].isin(["Italy", "Netherlands", "Germany", "England and Wales"])].copy()
    eu["país"] = eu["country"].map({"Italy": "Italia", "Netherlands": "Países Bajos", "Germany": "Alemania",
                "England and Wales": "Inglaterra y Gales"})
    it = europa[europa["country"] == "Italy"].set_index("year")["homicide_rate"]
    print(f"Italia: {it.loc[1375]} hacia 1375 → {it.loc[2023]} en 2023 ({it.loc[1375] / it.loc[2023]:.0f} veces menos)")
    
    fig, ax = plt.subplots(figsize=(14, 7))
    sns.lineplot(data=eu, x="year", y="homicide_rate", hue="país", palette=[NARANJA, AZUL, AQUA, AMARILLO],
            linewidth=2.2, ax=ax, hue_order=["Italia", "Países Bajos", "Alemania", "Inglaterra y Gales"])
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.axhspan(15, 30, color=NARANJA, alpha=0.12)
    ax.text(1990, 21, "nivel actual de México,\nColombia y Brasil", color=NARANJA, ha="right", va="center", fontsize=10)
    ax.set(title=f"Italia: de {it.loc[1375]} homicidios por 100 mil hacia 1375 a {it.loc[2023]} en 2023",
        xlabel="Año (antes de 1950: promedios de periodos de –2550 años)",
        ylabel="Homicidios por 100 mil hab. (escala log)")
    ax.legend(title="")
    guardar_y_mostrar(fig, "10_europa_700_anios")

def descriptiva(s):
    """Estadística descriptiva de una columna, con números de Python redondeados a 2 decimales."""
    s = s.dropna()
    return {"n": int(len(s)), "media": round(float(s.mean()), 2), "desviacion_estandar": round(float(s.std()), 2),
            "minimo": round(float(s.min()), 2), "percentil_25": round(float(s.quantile(0.25)), 2),
            "mediana": round(float(s.median()), 2), "percentil_75": round(float(s.quantile(0.75)), 2),
            "maximo": round(float(s.max()), 2), "sesgo": round(float(s.skew()), 2)}


def iqr(s):
    """Límites IQR y cuántos valores quedan fuera."""
    s = s.dropna()
    a, b = s.quantile([0.25, 0.75])
    r = b - a
    n = int(((s < a - 1.5 * r) | (s > b + 1.5 * r)).sum())
    return {"Q1": round(float(a), 2), "Q3": round(float(b), 2), "IQR": round(float(r), 2),
            "limite_inferior": round(float(a - 1.5 * r), 2), "limite_superior": round(float(b + 1.5 * r), 2),
            "n_outliers": n, "porcentaje": round(n / len(s) * 100, 2)}


def interpretar(r):
    """Fuerza y dirección de una correlación: débil < 0.3 ≤ moderada ≤ 0.7 < fuerte."""
    fuerza = "débil" if abs(r) < 0.3 else ("moderada" if abs(r) <= 0.7 else "fuerte")
    return f"{fuerza} {'positiva' if r >= 0 else 'negativa'}"


def guardar_resultados(paises, panel, ult, por_region, h1, h1b, r_spearman, r_pearson, r_share,
                       socio, comparacion, ipv):
    """Junta las cifras clave en resultados/eda_estadisticas.json y comprueba que el JSON es válido."""
    titulo_seccion("15. RESULTADOS EN JSON")
    anual = panel.groupby("year").agg(tasa_mediana=("homicide_rate", "median"), paises=("homicide_rate", "count"))
    anual = anual[anual["paises"] >= 100]
    resultados = {
        "proyecto": "Armas y homicidios en el mundo",
        "n_paises": int(len(paises)),
        "estadisticas_tasa_homicidio": descriptiva(paises["tasa_homicidio"]),
        "estadisticas_armas_por_100": descriptiva(paises["firearms_per_100_people"]),
        "outliers_iqr": {"tasa_homicidio_ultimo_anio": iqr(ult["latest_homicide_rate"]),
                         "atipicos_si_se_calcula_por_region": int(por_region.sum())},
        "correlaciones": {
            "armas_vs_homicidio_por_arma": {"n": int(len(h1)), "spearman": round(float(r_spearman), 2),
                                            "pearson": round(float(r_pearson), 2),
                                            "interpretacion": interpretar(r_spearman)},
            "tasa_homicidio_vs_pct_con_arma": {"n": int(len(h1b)), "spearman": round(float(r_share), 2),
                                               "interpretacion": interpretar(r_share)},
            "tasa_homicidio_vs_gini": {"n": int(len(socio)), "spearman": round(float(comparacion.loc[0, "Spearman"]), 2),
                                       "pearson": round(float(comparacion.loc[0, "Pearson"]), 2),
                                       "interpretacion": interpretar(comparacion.loc[0, "Spearman"])},
        },
        "violencia_de_pareja": {"observaciones": int(len(ipv)), "paises": int(ipv["iso3"].nunique()),
                                "mediana_pct_mujeres": round(float(ipv["Mujeres"].median()), 2),
                                "mediana_pct_hombres": round(float(ipv["Hombres"].median()), 2)},
        "tendencia_temporal": {"mediana_tasa_por_anio": {str(k): round(float(v), 2)
                                                         for k, v in anual["tasa_mediana"].items()},
                               "nota": "Solo años con al menos 100 países con dato"},
    }
    ruta = RESULTADOS / "eda_estadisticas.json"
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)
    with open(ruta, encoding="utf-8") as f:   # se vuelve a leer para comprobar que es JSON válido
        json.load(f)
    print(f"Resultados guardados en resultados/{ruta.name}")
def imprimir_conclusiones():
    """Conclusión, recomendaciones y limitaciones del proyecto."""
    titulo_seccion("16. CONCLUSIONES Y RECOMENDACIONES")
    print("""Conclusión: lo que separa a los países no es cuántas armas tienen sus habitantes, sino la región y la desigualdad. Donde hay mucha violencia, las armas son el medio, y la violencia contra las mujeres tiene otro origen: la pareja.
    
Recomendaciones:
    
    1. Medir mejor el medio de los homicidios: falta la tasa con arma en dos de cada tres filas país-año.
    2. Registrar por separado la violencia de pareja: solo 81 países tienen el dato.
    3. Comparar a cada país con su región, no con la media mundial (7.6), que no describe a ningún país típico.
    
Limitaciones: las armas son una sola foto de 2017; las relaciones son entre países y no prueban causas; antes de 1950, los datos de Europa son promedios de periodos de 25 a 50 años.""")

def main():
    configurar_estilo()
    print("Armas y homicidios en el mundo")
    print(f"Datos en: {DATOS}")
    armas, perfil, panel, europa = cargar_datos()
    bitacora = revisar_calidad(armas, perfil, panel, europa)
    paises = construir_tabla_paises(perfil, panel, bitacora)
    estadistica_descriptiva(paises)
    ult, por_region = atipicos_por_iqr(paises)
    h1, h1b, r_spearman, r_pearson, r_share = correlacion_armas(paises)
    armas_por_region(h1)
    socio, comparacion = desigualdad_pairplot(paises)
    mapa_calor_correlaciones(paises)
    tasas_sexo = brecha_por_sexo(panel)
    ipv = violencia_de_pareja(panel, tasas_sexo)
    volumen_contra_tasa(panel, paises)
    tendencias_latam(panel)
    europa_largo_plazo(europa)
    guardar_resultados(paises, panel, ult, por_region, h1, h1b, r_spearman, r_pearson, r_share,
                       socio, comparacion, ipv)
    imprimir_conclusiones()
    print(f"\nListo. Figuras en: {FIGURAS}")


if __name__ == "__main__":
    main()
    
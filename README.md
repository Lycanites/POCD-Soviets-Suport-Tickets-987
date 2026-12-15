<div align="center">

# Tickets_Soporte

**Programación para Ciencia de Datos — ESCOM**

</div>

---

> [!IMPORTANT]
>
> ## Equipos de proyecto: 4 integrantes
>
> El proyecto final se hace en **equipos de 4 personas**, no en parejas. Lo más
> probable es que se junten **dos parejas de prácticas**.
>
> **Qué tienen que hacer, a más tardar el martes 1 de diciembre:**
>
> 1. Ponerse de acuerdo con otra pareja.
> 2. Escribir en **este README** los **nombres completos de los 4 integrantes,
>    en orden alfabético por apellido**.
> 3. **Los dos repositorios tienen que traer la misma lista de 4 nombres.** La
>    otra pareja escribe los mismos 4 nombres en el README de _su_ repositorio.
>    Si la lista aparece en uno solo de los dos, el equipo no queda registrado.
>
> Las **prácticas se siguen entregando en pareja** y en este mismo repositorio;
> esto es solo para el proyecto y la presentación final.

## Integrantes

> **SEMILLA: 987**

|  Persona  | Nombre completo                 |
| :-------: | ------------------------------- |
| Persona A | Hernandez Castañeda Andre Alain |
| Persona B | Rivera Vallejo Axel             |

### Equipo de exposición

|  #  | Nombre completo                   |
| :-: | --------------------------------- |
|  1  | Arvizu Campos Gabriel Ivan        |
|  2  | Hernandez Castañeda Andre Alain   |
|  3  | Mendoza Garcia Alexis Maximiliano |
|  4  | Rivera Vallejo Axel               |

## Tema

Tickets_Soporte

## Tema de exposición

[Global Gun Violence & Civilian Firearms](https://www.kaggle.com/datasets/dhananjayk2609/global-gun-violence-and-civilian-firearms)

## Estructura del repositorio

```text
.
├── datos/
├── practica1/
│   ├── src/
│   └── resultados/
├── practica2/
│   ├── src/
│   └── resultados/
├── practica3/
│   ├── src/
│   └── resultados/
├── practica4/
│   ├── src/
│   └── resultados/
├── practica5/
│   ├── src/
│   └── resultados/
├── practica6/
│   ├── src/
│   └── resultados/
└── proyecto/
    ├── src/
    ├── resultados/
    └── datos/
```

---

# NOTAS DE CORRECCION

## Correccion solicitada:

> [!CAUTION]
> LO PRIMERO QUE LES DIJE. CREEN EL .gitignore PORQUE VAN A SUBIR LOS AMBIENTES VIRTUALES.
>
> AGREGA EL .gitignore PORQUE SUBISTE TODO EL AMBIENTE VIRTUAL.
>
> SI SIGUE LA CARPETA .VENV CUANDO VUELVA A HACER PULL, LES VOY A BAJAR 1 PUNTO POR CADA DIA QUE SIGA AHI

## 2. Observaciones del repositorio

> [!WARNING]
> 1- No tiene .gitignore<br>
> 2- No tiene requirements.txt en la raiz del repo<br>
> 3- No tiene la carpeta datos/<br>
> 4- No tiene las carpetas practica1 a practica6<br>
> 5- No tiene la carpeta proyecto/<br>
> 6- Tiene el entorno virtual (mi-proyecto/.venv/) subido al repositorio; debe agregarse a .gitignore y eliminarse del control de versiones

## 3. Correcciones realizadas

|                          |            |
| ------------------------ | ---------- |
| **Fecha de corrección:** | 19/09/2026 |
| **Hora:**                | 18:00 hrs. |

Se realizaron las siguientes correcciones:

- Se añadió el archivo **`.gitignore`** al repositorio.
- Se verificó que el entorno virtual general del repositorio **no fuera subido**.
- El directorio `mi-proyecto/.venv/` corresponde a un **entorno virtual perteneciente a una subcarpeta de prueba**, y no al entorno virtual general del repositorio.
- El entorno virtual general del repositorio no fue subido debido a la protección automática de **GitHub**.
- Se verificó la configuración para evitar que este tipo de archivos vuelva a ser incluido en futuros commits.
- Añadidas las carpetas con un .gitkeep para que se pueda visualizar a la hora de clonar el repositorio.

### Estado

> [!NOTE]
> **Corrección realizada y verificada al 19/09/2026 a las 18:00 hrs.**
>
> El archivo `.gitignore` ha sido añadido y se tomarán las medidas necesarias para evitar que los entornos virtuales sean incluidos nuevamente en el control de versiones.

---

## Avisos

> [!NOTE]
> **Aviso:** ya está disponible su dataset en `datos/` — `tickets_soporte-ruido_100.csv` (para pruebas rápidas) y `tickets_soporte-ruido_100000.csv` (el dataset real para sus prácticas). ¡Ya pueden empezar!

## Observaciones del profesor

### Práctica 4 — evaluación (9-dic-2026)

**Calificación: 100 / 100**

Entregada el **8-dic-2026 a las 22:13**, dentro del plazo (la entrega cerraba el mar 8-dic), así que no lleva penalización por retraso.

**Práctica correcta.** Los 11 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** Práctica correcta en los once bloques, con 8 funciones y el script más detallado del grupo (276 líneas). También reescribieron buena parte del README en esta entrega.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (3 funciones, pandas) | 12 | 12 |
| Encabezado del JSON: archivo, pareja, seed | 6 | 6 |
| `dimensiones` (separador `|` correcto) | 6 | 6 |
| `valores_faltantes` (total y por columna) | 10 | 10 |
| `duplicados` | 6 | 6 |
| `agrupacion_por_categoria` (`groupby`) | 12 | 12 |
| `validacion_email` (regex con `.str`) | 14 | 14 |
| `validacion_telefono` (regex con `.str`) | 12 | 12 |
| `comparacion_con_p2` | 6 | 6 |
| **Total** | **100** | **100** |

### Práctica 3 — evaluación (16-nov-2026)

> [!TIP]
> **Calificación: 100 / 100**

Entregada el **13-nov-2026 a las 18:37**, dentro del plazo (la entrega cerraba el vie 13-nov), así que no lleva penalización por retraso.

**Práctica correcta.** Los 9 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** Seis funciones y una rama de pruebas integrada a `main`. Práctica correcta, con el benchmark bien medido (factor 42.5x).

**Desglose:**

| Criterio                                       | Obtenido | Máximo  |
| ---------------------------------------------- | :------: | :-----: |
| Nombres exactos de los entregables             |    8     |    8    |
| Requisitos de Git (3+ commits, rama integrada) |    8     |    8    |
| Requisitos de código (NumPy, sin pandas)       |    12    |   12    |
| Encabezado del JSON: archivo, pareja, seed     |    6     |    6    |
| `numerica_1` (8 estadísticos)                  |    20    |   20    |
| `numerica_2` (8 estadísticos)                  |    16    |   16    |
| `outliers_numerica_1` (±3 desviaciones)        |    12    |   12    |
| `outliers_numerica_2` (±3 desviaciones)        |    10    |   10    |
| `benchmark` (NumPy vs bucle puro)              |    8     |    8    |
| **Total**                                      | **100**  | **100** |

### Práctica 2 — evaluación (27-oct-2026)

> [!TIP]
> **Calificación: 100 / 100**

Entregada el **25-oct-2026 a las 16:18**, dentro del plazo (la entrega cerraba el lun 26-oct), así que no lleva penalización por retraso.

**Práctica correcta.** Los doce criterios salieron completos: el JSON coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y promedios dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** 8 `lambda` —el uso más intensivo de programación funcional del grupo— y 9 commits sobre `practica2/`. Documentaron en su `README.md` la observación del paso 6 con sus propios números: 21 categorías en lugar de 7 por no unificar mayúsculas.

**Desglose:**

| Criterio                                                     | Obtenido | Máximo  |
| ------------------------------------------------------------ | :------: | :-----: |
| Nombres exactos de los entregables                           |    10    |   10    |
| Requisitos de Git (3+ commits, rama integrada)               |    8     |    8    |
| Requisitos de código (5 funciones, `lambda`, `map`/`filter`) |    12    |   12    |
| Encabezado del JSON: archivo, pareja, seed                   |    6     |    6    |
| `valores_unicos_categorica`                                  |    10    |   10    |
| `conteo_por_categoria`                                       |    10    |   10    |
| `categoria_mas_frecuente`                                    |    6     |    6    |
| `top_3_categorias`                                           |    8     |    8    |
| `estadisticas_numerica_1` (con mediana)                      |    12    |   12    |
| `estadisticas_numerica_2` (con mediana)                      |    8     |    8    |
| `promedio_por_categoria`                                     |    6     |    6    |
| `filtrado` (percentil 90)                                    |    4     |    4    |
| **Total**                                                    | **100**  | **100** |

### Práctica 1 — evaluación (8-oct-2026, 00:51 h)

> [!TIP]
> **Calificación: 100 / 100**

Entregada el **6-oct-2026 a las 19:02**, dentro del plazo (la entrega cerraba el mar 6-oct), así que no lleva penalización por retraso.

**Criterios cubiertos al 100%:** Estructura del monorepo (6/6); Nombres exactos de los entregables; Requisitos de Git (3+ commits, rama mergeada); Python puro (sin `csv` ni `pandas`, lectura con `open`); Formato del `resumen.txt` (encabezado y secciones); Encabezado: Archivo, Pareja, Seed; Dimensiones: filas, columnas, nombres; Primeras 5 filas (separadas con barra y espacios); Columna categórica (nombre, únicos, más frecuente); Columna numérica_1 (nombre, válidos, mín, máx); Calidad de datos (celdas vacías).

**Sin observaciones:** la entrega cumple con todo lo que pedía el enunciado. Buen trabajo.

**Desglose:**

| Criterio                                                | Obtenido | Máximo  |
| ------------------------------------------------------- | :------: | :-----: |
| Estructura del monorepo (6/6)                           |    8     |    8    |
| Nombres exactos de los entregables                      |    10    |   10    |
| Requisitos de Git (3+ commits, rama mergeada)           |    10    |   10    |
| Python puro (sin `csv` ni `pandas`, lectura con `open`) |    8     |    8    |
| Formato del `resumen.txt` (encabezado y secciones)      |    9     |    9    |
| Encabezado: Archivo, Pareja, Seed                       |    10    |   10    |
| Dimensiones: filas, columnas, nombres                   |    10    |   10    |
| Primeras 5 filas (separadas con barra y espacios)       |    5     |    5    |
| Columna categórica (nombre, únicos, más frecuente)      |    12    |   12    |
| Columna numérica_1 (nombre, válidos, mín, máx)          |    13    |   13    |
| Calidad de datos (celdas vacías)                        |    5     |    5    |
| **Total**                                               | **100**  | **100** |

### 26-sep-2026

**Estatus:** 6/6 de la estructura esperada.

Siguen con la estructura completa, sin pendientes.

### 23-sep-2026

**Estatus:** 6/6 de la estructura esperada.

¡Felicidades, completaron toda la estructura! Terminaron `proyecto/` con `datos/`, `resultados/` y `src/`.

> [!NOTE]
> **Práctica 1 ya está disponible.** La encontrarán en `labs/P1/P1_setup_reconocimiento.md`, dentro del repositorio del profesor: https://github.com/ESCOMLCD/pcd202701/blob/main/labs/P1/P1_setup_reconocimiento.md — léanla completa antes de empezar a programar, ahí está todo lo que deben hacer, el formato exacto de `resumen.txt` y la fecha de entrega (mar 6-oct).

### 22-sep-2026

**Estatus:** 5/6 de la estructura esperada.

Buen avance: ya completaron `src/` y `resultados/` en `practica2` a `practica6` (antes solo `practica1` estaba completa). Les falta terminar `proyecto/`: crear dentro las carpetas `src/`, `resultados/` y `datos/`.

---

# Practicas

### Práctica 2 — Procesamiento de datos con Python puro

Análisis del dataset completo (100,000 registros) usando solo la biblioteca estándar. El código utiliza funciones reutilizables y programación funcional (lambda, map, filter), sin csv, pandas, collections.Counter ni statistics.

El script `practica2/src/analisis_python.py` calcula:

- los valores únicos y el conteo por categoría de categoria_problema;
- la categoría más frecuente y el top 3;
- el mínimo, el máximo, el promedio y la mediana de tiempo_resolucion_hrs y nivel_prioridad;
- el promedio de tiempo_resolucion_hrs por categoría;
- los registros por encima del percentil 90 de tiempo_resolucion_hrs.

Para ejecutarlo, desde la raíz del repositorio:

```bash
python practica2/src/analisis_python.py
```

El resultado se guarda en `practica2/resultados/analisis_python.json`.

> [!WARNING]
> **Observación: variantes de escritura en las categorías**
>
> Como solo aplicamos .strip(), sin unificar mayúsculas ni minúsculas, salieron 21 categorías en lugar de 7. Cada categoría real aparece escrita de tres formas: Cuenta, CUENTA y cuenta.
>
> Esto afecta a promedio_por_categoria, porque una misma categoría queda partida en tres promedios distintos. Por ejemplo, Cuenta promedia 20.38 hrs, CUENTA 15.06 hrs y cuenta 17.01 hrs. Las variantes con pocos registros (unos 250–320 cada una) dan promedios más inestables que la forma principal (unos 13,500). Esto lo vamos a corregir en P4 y P5 con pandas.
>
> También notamos valores fuera de rango en las columnas numéricas. Hay tiempos de resolución negativos (mínimo de -304 hrs) y niveles de prioridad de -50 y 600. Son ruido del dataset que todavía no se limpia en esta práctica.

### Práctica 3 — Estadística descriptiva con NumPy

Análisis del dataset completo (100,000 registros) usando NumPy y la biblioteca estándar, sin utilizar pandas ni el módulo `csv`. El código implementa funciones modulares para procesamiento vectorizado, análisis estadístico y pruebas de rendimiento.

El script `practica3/src/analisis_numpy.py` calcula:
la carga de las dos columnas numéricas (`tiempo_resolucion_hrs` y `nivel_prioridad`) localizándolas de forma dinámica por su nombre en la cabecera; el resumen estadístico completo de ambas columnas obteniendo 8 métricas clave (`n_valores_validos`, `media`, `desviacion_estandar` poblacional con `ddof=0`, `minimo`, `maximo`, `mediana`, `percentil_25` y `percentil_75`); la detección de valores atípicos (outliers) mediante el método de $\pm 3$ desviaciones estándar, reportando límites inferior y superior, número de outliers, porcentaje, y los valores mínimo y máximo atípicos; y un benchmark que mide y compara el tiempo de cálculo de la media y la desviación estándar entre un bucle `for` de Python puro y el enfoque vectorizado de NumPy utilizando `time.perf_counter()`.

Para ejecutarlo, desde la raíz del repositorio:

```bash
python practica3/src/analisis_numpy.py
```

El resultado se guarda en `practica3/resultados/analisis_numpy.json`.

> [!NOTE]
> **Observación: rendimiento y comportamiento de los outliers**
>
> El benchmark evidenció de forma drástica la ventaja de NumPy: mientras que el bucle de Python puro procesa los datos elemento por elemento de forma iterativa, el bloque vectorizado de NumPy realiza el cálculo en milisegundos, logrando un factor de velocidad muy elevado gracias a sus bloques de memoria contigua y ejecución en C.
>
> Ademas, se notó que la regla de $\pm 3$ desviaciones estándar sigue incluyendo el ruido numérico heredado de las fases previas (como los tiempos de resolución negativos y valores extremos en el nivel de prioridad). Al tratarse de datos válidos bajo las reglas de esta práctica, dichos valores participan en el cálculo de la media y la desviación estándar, afectando sutilmente la amplitud de los límites de detección.

### Práctica 4 — Exploración con pandas y expresiones regulares

Diagnóstico exploratorio del dataset completo (`tickets_soporte-ruido_100000.csv`, semilla `987`, 103,000 filas y 9 columnas) utilizando **pandas** y expresiones regulares vectorizadas con el accessor `.str`, sin modificar el archivo original.

El script `practica4/src/exploracion_pandas.py` genera `practica4/resultados/exploracion.json` y calcula:

- **Dimensiones y valores faltantes:** `103000` filas y `9` columnas; `32959` celdas vacías en total, con desglose por columna (`0` en `id` y entre `4110` y `4133` en el resto).
- **Duplicados:** `3000` filas duplicadas exactas (`2.91%`). Al contrastar `df.duplicated().sum()` (`3000`) frente a `df["id"].duplicated().sum()` (`3000`), los dos conteos coinciden: cada `id` repetido corresponde a una copia idéntica de la fila, sin registros que compartan `id` con datos distintos.
- **Promedio por categoría sin limpiar:** promedio de `tiempo_resolucion_hrs` agrupado por `categoria_problema` (`groupby`), conservando las 28 variantes tal como aparecen antes de limpiar (mayúsculas, minúsculas y espacios extra). El promedio más alto corresponde a `"  Conexion  "` con `25.44` sobre solo `n = 253` registros, frente a `n = 12927` del grupo más grande (`"Seguridad"`), por lo que ese máximo proviene de un grupo pequeño y es poco representativo. Lo mismo ocurre con el más bajo, `"FACTURACION"` con `14.93` sobre `n = 265`: los dos extremos salen de variantes mal capturadas, no de las categorías principales.
- **Validación con regex (`.str.match`):** evaluación sobre valores no nulos para `email` (`^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$`, `7.98%` inválidos sobre `98883` no nulos) y `telefono` (`^\d{2}-\d{4}-\d{4}$`, `9.98%` inválidos sobre `98878` no nulos), reportando válidos, inválidos, porcentaje sobre no nulos y 5 ejemplos reales por columna.
- **Comparación con la Práctica 2:** contraste del promedio general de `tiempo_resolucion_hrs` en pandas (`18.67`) frente a `practica2/resultados/analisis_python.json` (`18.67`), con diferencia de `0.0`. pandas leyó la columna como `float64` y no hubo valores no vacíos imposibles de convertir a número, así que ambas prácticas promediaron exactamente los mismos valores (sin celdas vacías y conservando los negativos).

Para ejecutarlo desde la raíz del repositorio (con el entorno virtual `.venv` activo):

```bash
python3 practica4/src/exploracion_pandas.py
```

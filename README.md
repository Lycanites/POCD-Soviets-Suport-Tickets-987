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

### Práctica 6 — evaluación (16-dic-2026)

**Calificación: 100 / 100**

Entregada el **15-dic-2026 a las 23:20**, dentro del plazo (la entrega cerraba el lun 15-dic), así que no lleva penalización por retraso.

**Práctica correcta.** Los 12 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** Práctica correcta en los doce criterios, cerrando las seis prácticas del curso completas.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los entregables | 6 | 6 |
| Requisitos de Git (3+ commits, rama integrada) | 7 | 7 |
| Requisitos de código (4 funciones, matplotlib, sin seaborn) | 9 | 9 |
| Encabezado del JSON: archivo, pareja, seed | 4 | 4 |
| Las cuatro figuras (nombre literal y > 20 KB) | 18 | 18 |
| `n_filas` (coincide con su propio CSV limpio) | 4 | 4 |
| `estadisticas_numerica_1` (8 números + sesgo) | 12 | 12 |
| `estadisticas_numerica_2` (8 números + sesgo) | 10 | 10 |
| `outliers_iqr` (método IQR en las dos numéricas) | 12 | 12 |
| `correlacion` (Pearson e interpretación) | 8 | 8 |
| `tendencia_temporal` (mes, día y hora) | 7 | 7 |
| `variables_derivadas` | 3 | 3 |
| **Total** | **100** | **100** |

### Práctica 5 — evaluación (16-dic-2026)

**Calificación: 100 / 100**

Entregada el **15-dic-2026 a las 22:41**, dentro del plazo (la entrega cerraba el lun 15-dic), así que no lleva penalización por retraso.

**Práctica correcta.** Los 14 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** Práctica correcta, con 14 funciones y las cuentas de filas cuadrando al primer intento, que es donde más equipos tropezaron.

**Desglose:**

| Criterio | Obtenido | Máximo |
|---|:---:|:---:|
| Nombres exactos de los 3 entregables | 8 | 8 |
| Requisitos de Git (3+ commits, rama integrada) | 8 | 8 |
| Requisitos de código (5 funciones, pandas) | 8 | 8 |
| Encabezado de la bitácora | 4 | 4 |
| El `{tema}-limpio.csv` releído y verificado | 16 | 16 |
| `filas_entrada` / `filas_salida` y que las cuentas cuadren | 6 | 6 |
| `duplicados` | 3 | 3 |
| `categorica` (paso 2) | 7 | 7 |
| `formatos_fecha` (paso 3) | 7 | 7 |
| `formatos_telefono` (paso 4) | 6 | 6 |
| `emails` (paso 5) | 4 | 4 |
| `outliers` (pasos 6 y 7) | 10 | 10 |
| `valores_faltantes` (paso 8) | 6 | 6 |
| `agrupacion_datos_limpios` (paso 9) | 7 | 7 |
| **Total** | **100** | **100** |

### Práctica 4 — evaluación (9-dic-2026)

**Calificación: 100 / 100**

Entregada el **8-dic-2026 a las 22:13**, dentro del plazo (la entrega cerraba el mar 8-dic), así que no lleva penalización por retraso.

**Práctica correcta.** Los 11 criterios salieron completos: el resultado coincide campo por campo con la solución de referencia de su tema y su semilla —conteos exactos y valores numéricos dentro de tolerancia— y el código cumple todos los requisitos. Nada que corregir.

**Lo que destaca:** Práctica correcta en los once bloques, con 8 funciones y el script más detallado del grupo (276 líneas). También reescribieron buena parte del README en esta entrega.

**Desglose:**

| Criterio                                       | Obtenido | Máximo  |
| ---------------------------------------------- | :------: | :-----: |
| Nombres exactos de los entregables             |    8     |    8    |
| Requisitos de Git (3+ commits, rama integrada) |    8     |    8    |
| Requisitos de código (3 funciones, pandas)     |    12    |   12    |
| Encabezado del JSON: archivo, pareja, seed     |    6     |    6    |
| `dimensiones` (separador `\|` correcto)        |    6     |    6    |
| `valores_faltantes` (total y por columna)      |    10    |   10    |
| `duplicados`                                   |    6     |    6    |
| `agrupacion_por_categoria` (`groupby`)         |    12    |   12    |
| `validacion_email` (regex con `.str`)          |    14    |   14    |
| `validacion_telefono` (regex con `.str`)       |    12    |   12    |
| `comparacion_con_p2`                           |    6     |    6    |
| **Total**                                      | **100**  | **100** |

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

# Prácticas

### Práctica 1 — Setup y primer reconocimiento del dataset

Lectura del dataset completo (`tickets_soporte-ruido_100000.csv`, 103,000 filas y 9 columnas) con Python puro, abriendo el archivo con `open`, sin `csv` ni `pandas`.

El script `practica1/src/resumen.py` genera `practica1/resultados/resumen.txt` con:

- el encabezado con archivo, pareja y semilla;
- las dimensiones y los nombres de las columnas;
- las primeras 5 filas;
- los valores únicos y el más frecuente de `categoria_problema` (21 variantes; `Seguridad` con 13,729 apariciones);
- los valores válidos, el mínimo y el máximo de `tiempo_resolucion_hrs` (98,884 válidos, de −304.0 a 3900.0);
- las celdas vacías en total (32,959) y por columna.

Para ejecutarlo, desde la raíz del repositorio:

```bash
python practica1/src/resumen.py
```

### Práctica 2 — Procesamiento de datos con Python puro

Análisis del dataset completo (103,000 filas) usando solo la biblioteca estándar. El código utiliza funciones reutilizables y programación funcional (lambda, map, filter), sin csv, pandas, collections.Counter ni statistics.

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

Análisis del dataset completo (103,000 filas) usando NumPy y la biblioteca estándar, sin utilizar pandas ni el módulo `csv`. El código implementa funciones modulares para procesamiento vectorizado, análisis estadístico y pruebas de rendimiento.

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

### Práctica 5 — Limpieza integral del dataset

Limpieza del dataset completo (`tickets_soporte-ruido_100000.csv`, semilla `987`, 103,000 filas) con **pandas** y **regex**, en los ocho pasos y el orden que fija el enunciado. El archivo original se lee y nunca se modifica.

El script `practica5/src/limpieza.py` (una función por paso) genera en `practica5/resultados/`:

- `tickets_soporte-limpio.csv`: separado por coma, sin índice, con las 9 columnas originales más `email_valido`.
- `log_limpieza.json`: la bitácora de cada paso.

**Cuentas:** `103000` filas de entrada − `3000` duplicados − `2691` outliers de `tiempo_resolucion_hrs` − `4365` outliers de `nivel_prioridad` − `16` filas por nulos = **`92928` filas de salida**. El script verifica con un `assert` que la resta cuadre.

#### Decisiones y filas afectadas

- **Duplicados:** `drop_duplicates()` sobre todas las columnas, `3000` filas eliminadas (las mismas que se detectaron en la P4).
- **Categórica:** `.str.strip().str.title()`. Las 28 variantes de la P4 colapsan a las **7 categorías reales**; cambiaron `5742` celdas. Solo se cuentan las que tenían valor, porque en pandas `NaN != NaN` da `True`.
- **Fechas (criterio para las ambiguas):** en lugar de `format="mixed"`, cada formato se reconoce con una regex y se convierte con su formato explícito, para que pandas no adivine el orden de día y mes:
  - `DD/MM/YYYY HH:MM` (con diagonal) → día primero;
  - `MM-DD-YYYY` (guiones, año de 4 dígitos) → mes primero;
  - `DD-MM-YY HH:MM:SS` (año de 2 dígitos) → día primero;
  - `YYYYMMDD` → formato compacto;
  - `DD de mes de YYYY` → el mes se traduce del español con un diccionario antes de convertir.

  Se corrigieron `9606` fechas y la conversión creó **`0` NaT**. Las fechas que venían sin hora quedan a las `00:00:00`.

- **Teléfonos:** se extraen los dígitos. Con más de 10 se toman los últimos 10 (prefijo `+52`); con menos de 10 se dejan vacíos porque están truncados. Se corrigieron `9609`, de los cuales `1912` truncados quedaron vacíos.
- **Correos:** no se corrigen, solo se marcan en `email_valido`. Hay `7682` inválidos, contra `7891` de la P4 sobre las 103,000 filas: un 2.6 % menos, en línea con el 2.91 % de duplicados que ya se quitaron.
- **Punto decimal recorrido:** los valores mayores que media + 5σ (σ muestral) se dividen entre 10 y se redondean a 2 decimales: `262` en `tiempo_resolucion_hrs` y `109` en `nivel_prioridad`.
- **Outliers (criterio):** después de corregir los decimales se eliminan las filas fuera de ±3σ (σ muestral, `Series.std()`). Se procesa primero `tiempo_resolucion_hrs` (`2691` filas) y luego `nivel_prioridad` (`4365` filas), en secuencia, para no contar dos veces una fila.
- **Nulos (criterio):** se eliminan las filas con más de 3 de las 9 columnas originales vacías (`16` filas). Se imputa la mediana en las numéricas (`3791` y `3867` valores) y la moda en la categórica (`3709` valores, todos a `Seguridad`).

#### Comparación con la agrupación de la P4

|                  | Categoría con promedio más alto        | Categoría con promedio más bajo       | Categorías |
| ---------------- | -------------------------------------- | ------------------------------------- | :--------: |
| P4 (sin limpiar) | `"  Conexion  "` — `25.44` h (n = 253) | `"FACTURACION"` — `14.93` h (n = 265) |     28     |
| P5 (limpio)      | `Otro` — `12.27` h                     | `Conexion` — `11.97` h                |     7      |

En la P4, los dos extremos salían de variantes mal capturadas con unos 250 registros, y entre el más alto y el más bajo había 10.51 h de diferencia. Con los datos limpios, las 7 categorías quedan entre `11.97` y `12.27` h: una diferencia de `0.30` h. `Conexion` pasa de tener el promedio más alto (en su variante con espacios) a tener el más bajo. El ranking cambió por completo y lo que antes parecía una diferencia entre categorías era ruido de captura.

Para ejecutarlo, desde la raíz del repositorio (con el entorno virtual `.venv` activo):

```bash
python3 practica5/src/limpieza.py
```

> [!NOTE]
> **Observación: valores imposibles que sobreviven a la regla de ±3σ**
>
> La regla de ±3σ no quita valores imposibles que caen dentro del rango: en el CSV limpio siguen `1234` tiempos de resolución negativos y `1192` niveles de prioridad ≤ 0. No los eliminamos porque el enunciado fija la estrategia de referencia, pero hay que tenerlos en cuenta en la P6. Además, la moda imputada hace que `Seguridad` tenga unos 3,700 registros más que las otras categorías.

### Práctica 6 — Análisis exploratorio y visualización con Matplotlib

Análisis exploratorio del dataset limpio de la P5 (`practica5/resultados/tickets_soporte-limpio.csv`, `92928` filas) con pandas y Matplotlib, sin Seaborn. El script guarda las figuras sin mostrarlas (no usa `plt.show()`).

El script `practica6/src/eda_matplotlib.py` genera en `practica6/resultados/`:

- `eda_estadisticas.json`: estadística descriptiva y sesgo de las dos numéricas, outliers por IQR, correlación de Pearson, tendencia por mes, día y hora, y las variables derivadas.
- `fig1_histograma.png`: histograma de `tiempo_resolucion_hrs` con la media (y la mediana) marcadas.
- `fig2_boxplot.png`: una caja por cada una de las 7 categorías, ordenadas por mediana.
- `fig3_tendencia.png`: el promedio por mes y el promedio por hora, en dos paneles.
- `fig4_correlacion.png`: scatter de `nivel_prioridad` contra `tiempo_resolucion_hrs`, coloreado por categoría, con el coeficiente en el título.

Las variables derivadas son `mes`, `dia_semana` (0 = lunes), `hora` y la longitud en caracteres de `descripcion_ticket`. El script verifica con `assert` que los rangos sean correctos (mes 1–12, día 0–6, hora 0–23) y que el 2024-01-01 caiga en lunes.

#### Hallazgos

1. **El tiempo de resolución está sesgado a la derecha.** Sobre `92928` tickets, la media es `12.08` h y la mediana `9.40` h: la media queda `2.68` h (un 29 %) por encima de la mediana, con un sesgo de `3.06`. La mediana describe mejor un ticket típico. Por IQR, `2549` tickets (`2.74%`) caen fuera de `[-18.95, 39.05]` h (`fig1`).
2. **Los tickets de fin de semana tardan más del doble.** El sábado promedia `20.44` h (`12647` tickets) y el domingo `20.52` h (`12668` tickets), contra entre `8.66` y `8.94` h de lunes a viernes (entre `12547` y `12991` tickets por día). Como todos los días tienen un volumen parecido, el pico no viene de un grupo chico. Por mes, el promedio baja de `14.46` h en enero a `9.82` h en diciembre, con entre `6946` y `7617` tickets por mes (`fig3`).
3. **No encontramos relación entre la prioridad y el tiempo de resolución.** El Pearson global es `r = -0.07` (débil negativa). Dentro de cada categoría va de `-0.081` a `-0.062`, así que no hay una mezcla de categorías que esté escondiendo o inflando la correlación (`fig4`). Tampoco encontramos diferencia entre categorías: las 7 tienen la misma mediana (`9.40` h) y sus promedios van de `11.97` a `12.27` h (`fig2`).

#### Notas de método

- **Picos por promedio, no por volumen.** El JSON reporta `mes_pico = 1`, `dia_pico = domingo` y `hora_pico = 1` (`15.66` h sobre `3422` tickets), que son los picos del promedio. No usamos el volumen por hora porque está distorsionado: la hora 0 concentra `8815` tickets contra unos 3,500 en cada una de las demás, y la diferencia son las `5303` fechas que llegaron sin hora y que la P5 dejó a las `00:00:00`.
- **Outliers por IQR.** Los porcentajes (`2.74%` en `tiempo_resolucion_hrs` y `4.06%` en `nivel_prioridad`) quedan por debajo del 5 %. En la `fig2` las 7 cajas están al mismo nivel, así que la columna no es una mezcla de categorías con niveles distintos.
- **Orden de la `fig2`.** Las cajas se ordenan por mediana, pero las 7 medianas empatan en `9.40` h, así que el orden que se ve coincide con el alfabético.
- **Jitter en la `fig4`.** `nivel_prioridad` es discreta, así que al eje x se le agregó un jitter de ±0.15 (indicado en la etiqueta) para que los puntos no se apilen en columnas. Los puntos se dibujan en orden aleatorio con `alpha=0.15`.
- **Fechas vacías.** Las `3688` filas sin `timestamp` no entran en los promedios temporales.

Para ejecutarlo, desde la raíz del repositorio (con el entorno virtual `.venv` activo):

```bash
python3 practica6/src/eda_matplotlib.py
```

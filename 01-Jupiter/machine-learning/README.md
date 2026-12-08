# Clasificación de género musical | Machine Learning

Esta parte del **Proyecto Júpiter** documenta la preparación de datos y el proceso de clasificación de géneros musicales desarrollado en equipo, y destaca los notebooks de **Random Forest** y **GRU** realizados por Alejandro.

## Objetivo y método

Clasificar canciones en **10 géneros musicales** (`id_genero`) a partir de características de audio. El conjunto de la entrega incluye 1.000 canciones equilibradas por género.

El equipo utilizó una división compartida de **800 canciones de entrenamiento y 200 de prueba**, estratificada por género, con semilla `42` y separada por `id_cancion`. Esto evita que fragmentos de una misma canción aparezcan tanto en entrenamiento como en prueba. Las métricas principales fueron **accuracy** y **F1 macro**.

## Organización de esta carpeta

| Ruta | Contenido |
|---|---|
| `Trabajo previo/` | Exploración y scripts de preparación de tablas y del reparto de entrenamiento/prueba. |
| `Algoritmos/Alex - RandomForestClassifier.ipynb` | Modelo Random Forest y evaluación mediante voto mayoritario por canción. |
| `Algoritmos/Alex - GRU.ipynb` | Modelo GRU para secuencias de fragmentos de una canción. |
| `Algoritmos/Comparativa final.ipynb` | Resumen **colaborativo** de los modelos evaluados durante la entrega. |
| `datos originales/` y `datos preprocesados/` | Directorios de referencia: los CSV no se incluyen en este repositorio. |

La comparativa puede mencionar modelos de otras personas del equipo (LightGBM, XGBoost, KNN, Naive Bayes, ANN, RNN y LSTM), pero **sus notebooks no están publicados aquí**.

## Preparación y ejecución

Los notebooks del trabajo previo documentan la construcción de tablas de audio de **30 segundos** y de fragmentos de **3 segundos**, además de la generación de identificadores para entrenamiento y prueba (`ids_train.csv` e `ids_test.csv`).

Para reproducir los experimentos se necesitarían los CSV originales y preprocesados de la entrega. Esos archivos no están publicados, por lo que **no se garantiza la ejecución directa de los notebooks descargados**. Las salidas que figuran en los notebooks corresponden a la entrega académica y no se han recalculado en esta versión.

## Resultados de referencia

Según los resultados registrados en el proyecto:

- **Random Forest:** accuracy aproximada de **0,81** con agregación por voto mayoritario a nivel de canción.
- **GRU:** accuracy aproximada de **0,72**.

Estos resultados deben leerse en el contexto de la evaluación académica y no como métricas obtenidas en una ejecución nueva del repositorio.

## Autoría

Los modelos **Random Forest** y **GRU** son aportaciones de Alejandro. La metodología común, la preparación compartida y la comparativa final pertenecen al trabajo colaborativo del equipo Júpiter.

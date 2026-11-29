# Proyecto Júpiter — Máster Data Analytics & Data Science

Proyecto académico **colaborativo** realizado durante el Máster en Data Analytics & Data Science de Pontia (2026). El caso de estudio parte de **Pontify**, una plataforma musical ficticia, y aborda el proceso completo: preparación de datos, modelado SQL, definición de KPIs, visualización con Power BI y clasificación de géneros musicales mediante aprendizaje automático.

> **Sobre este repositorio:** documenta el proyecto completo y destaca mis aportaciones personales. No contiene todos los notebooks desarrollados por el equipo ni los conjuntos de datos originales.

## Objetivos

- Analizar datos sobre canciones, artistas, listas, favoritos y características de audio.
- Construir un modelo relacional y responder preguntas de negocio mediante consultas SQL.
- Diseñar indicadores y visualizaciones en Power BI.
- Preparar datos para entrenar y comparar modelos de clasificación de géneros musicales.

## Mi aportación

Dentro del trabajo en equipo, mis contribuciones incluyeron:

- **Análisis y preparación de datos:** exploración de listas y favoritos, y participación en el tratamiento de los datos.
- **SQL y KPIs:** desarrollo de parte de las consultas utilizadas para responder las preguntas de negocio. El conjunto de KPIs del repositorio pertenece a la entrega colaborativa.
- **Machine Learning:** preparación/selección de los conjuntos de entrenamiento y prueba y desarrollo de **Random Forest** y **GRU** para clasificar géneros musicales.
- **Business Intelligence:** participación en la definición y elaboración de indicadores del dashboard.
- **Documentación:** colaboración en la explicación del proceso y los resultados.

## Estructura

| Carpeta | Contenido |
|---|---|
| [`eda/`](eda/) | Notebooks de exploración y tratamiento de datos utilizados en el proyecto. |
| [`sql/`](sql/) | Creación del esquema relacional y consultas de KPIs de la entrega en equipo. |
| [`machine-learning/`](machine-learning/) | Preparación de datos, división entrenamiento/prueba, mis notebooks de **Random Forest** y **GRU**, y una comparativa del trabajo conjunto. |
| [`dashboard/`](dashboard/) | Galería con las **5 páginas** del informe de Power BI y el PDF exportado. |
| [`assets/`](assets/) | Esquema del modelo de datos. |

## Modelo relacional y KPIs

![Modelo relacional](assets/modelo_relacional.png)

La solución organiza información sobre el catálogo musical y su uso para facilitar consultas y el cálculo de indicadores. El esquema y las consultas proceden de una práctica académica; algunas restricciones de integridad requieren revisión antes de considerar el modelo apto para producción.

## Clasificación de géneros musicales

El equipo comparó distintas técnicas de Machine Learning y Deep Learning. **En este repositorio destaco los dos modelos que desarrollé:**

| Modelo | Enfoque |
|---|---|
| **Random Forest** | Clasificación a partir de características de audio, agregando predicciones de fragmentos por voto mayoritario para obtener la clase de cada canción. |
| **GRU** | Red neuronal recurrente que utiliza secuencias de fragmentos de audio de una canción. |

Para hacer la comparación, se utilizó una división compartida de **800 canciones de entrenamiento y 200 de prueba**, estratificada por género y separada por identificador de canción para evitar que fragmentos de la misma canción aparezcan en ambos conjuntos.

En los resultados de la entrega académica, Random Forest obtuvo aproximadamente **0,81 de accuracy** mediante votación por canción y GRU alrededor de **0,72**. Son resultados registrados en la entrega; **no se han vuelto a entrenar ni verificado de forma independiente** al preparar este repositorio.

Más detalles en [`machine-learning/README.md`](machine-learning/README.md).

## Dashboard de Power BI

El informe de **Pontify**, desarrollado en equipo, presenta KPIs de reproducción, catálogo, discográficas, consumo, artistas y comunidad musical. Incluye cinco páginas con filtros y distintas visualizaciones; las capturas son una **exportación estática** de Power BI, no un dashboard interactivo.

![Resumen Ejecutivo del dashboard Power BI de Pontify](dashboard/images/01_resumen_ejecutivo.png)

**[Ver las cinco páginas con su explicación](dashboard/README.md)** · **[Abrir el informe completo en PDF](dashboard/Proyecto_Genero_Musical.pdf)**

El archivo `.pbix` no está incluido en el repositorio; las imágenes y el PDF proceden de la exportación del informe original.

## Datos y reproducibilidad

Los archivos CSV/JSON originales **no están publicados**. Los notebooks incluyen código y, cuando estaban presentes, resultados guardados de la entrega. Para ejecutarlos de nuevo hacen falta los datos correspondientes y preparar el entorno; no se ha comprobado la ejecución completa desde cero.

## Equipo y autoría

Este proyecto académico fue **desarrollado en equipo**. Este repositorio reúne una selección de mis aportaciones y materiales de elaboración conjunta, identificados como tales. La publicación de los entregables compartidos debe contar con la autorización correspondiente y respetar las condiciones de la formación.

## Estado

**Versión en revisión para portfolio.** Las cinco páginas del dashboard ya están documentadas. Queda revisar los notebooks conservados, comprobar que la documentación coincide con los archivos publicados y confirmar los permisos antes de hacer público el repositorio.

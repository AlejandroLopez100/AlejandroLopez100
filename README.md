# Proyecto Júpiter | Data Analytics, BI y Machine Learning

Proyecto académico **colaborativo** realizado durante el Máster en Data Analytics & Data Science de Pontia (2026). El caso de estudio parte de **Pontify**, una plataforma musical ficticia, y aborda el proceso completo: preparación de datos, modelado SQL, definición de KPIs, visualización con Power BI y clasificación de géneros musicales mediante aprendizaje automático.

> **Sobre este repositorio:** documenta el proyecto completo y destaca mis aportaciones personales. No contiene todos los notebooks desarrollados por el equipo ni los conjuntos de datos originales.

## Objetivos

- Analizar datos sobre canciones, artistas, listas, favoritos y características de audio.
- Construir un modelo relacional y responder preguntas de negocio mediante consultas SQL.
- Diseñar indicadores y visualizaciones en Power BI.
- Preparar datos para entrenar y comparar modelos de clasificación de géneros musicales.
- Explorar las posibilidades y limitaciones de un prototipo de IA generativa.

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
| [`generative-ai/`](generative-ai/) | Experimentos académicos de IA generativa realizados en el proyecto. |
| [`dashboard/`](dashboard/) | Documentación del dashboard elaborado en Power BI; capturas pendientes de incorporar. |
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

El dashboard fue desarrollado en equipo. El archivo `.pbix` no está incluido en esta versión inicial y todavía faltan capturas para mostrar visualmente los resultados. Consulta [`dashboard/`](dashboard/).

## Experimento de IA generativa

El material de [`generative-ai/`](generative-ai/) documenta una exploración académica. **No debe interpretarse como una aplicación funcional que transforma un archivo de audio en otro género**: el notebook principal solicita una respuesta de texto al modelo generativo.

## Datos y reproducibilidad

Los archivos CSV/JSON originales **no están publicados**. Los notebooks incluyen código y, cuando estaban presentes, resultados guardados de la entrega. Para ejecutarlos de nuevo hacen falta los datos correspondientes y preparar el entorno; no se ha comprobado la ejecución completa desde cero.

## Equipo y autoría

Proyecto desarrollado por **Alejandro López, Ana Pilar Uceda, Gema Valenzuela y Miriam del Hoyo**. Este repositorio diferencia mis aportaciones de los componentes elaborados colectivamente. El uso público de materiales compartidos queda sujeto a la autorización del equipo y a las condiciones de la formación.

## Estado

**Versión en revisión para portfolio.** Próximos pasos: incorporar imágenes del dashboard, revisar los notebooks conservados, ajustar la documentación a los archivos publicados y comprobar permisos antes de hacer público el repositorio.

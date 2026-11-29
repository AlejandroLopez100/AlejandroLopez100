# Proyecto Júpiter · Data Analytics, Business Intelligence y Machine Learning

Proyecto académico colaborativo desarrollado durante el Máster en Data Analytics & Data Science de **Pontia** (2026). El caso plantea la transformación de los datos de una plataforma musical ficticia, *Pontify*, para analizar la actividad del catálogo y estudiar la clasificación automática de géneros musicales.

## Objetivos

- Preparar y explorar datos de canciones, artistas, listas, favoritos, reproducciones y características de audio.
- Diseñar un modelo relacional SQL y responder preguntas de negocio mediante consultas y KPIs.
- Construir un dashboard de Business Intelligence en Power BI.
- Comparar modelos de Machine Learning y Deep Learning para clasificar géneros musicales.
- Explorar una propuesta de IA generativa para la adaptación de estilo musical.

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| [`eda/`](eda/) | Nueve notebooks de exploración, limpieza y preparación de datos. |
| [`sql/`](sql/) | Script de creación de tablas y consultas SQL para responder los KPIs; incluye comentarios de autoría. |
| [`machine-learning/`](machine-learning/) | Preparación de datos, partición de entrenamiento y prueba, modelos y comparativa final. |
| [`generative-ai/`](generative-ai/) | Experimentos con modelos generativos y prompts para transformación de género. |
| [`dashboard/`](dashboard/) | Notas sobre el dashboard final de Power BI. |
| [`assets/`](assets/) | Diagrama del modelo de datos. |

## Modelo relacional

![Diagrama relacional de Júpiter](assets/modelo_relacional.png)

Las tablas relacionan canciones con entidades del catálogo y datos de consumo. El script SQL documenta la estructura creada durante el ejercicio. Las restricciones de integridad y las claves de algunas tablas son un área a revisar antes de presentar el esquema como una implementación de producción.

## Machine Learning

Se evaluaron varias familias de modelos, entre ellas **Random Forest, LightGBM, XGBoost, KNN, Naive Bayes, ANN, RNN, LSTM y GRU**. Para compararlos, el equipo utilizó una partición común de **800 canciones de entrenamiento y 200 de prueba**, estratificada por género y separada por identificador de canción para evitar fuga de información entre fragmentos de la misma canción.

En la evaluación académica se destacó el resultado del **Random Forest con votación mayoritaria por canción (~0,81 de accuracy)** y el de una **GRU secuencial (~0,72)**. Las métricas proceden de la entrega; los modelos no se han vuelto a entrenar durante la preparación de este repositorio. Para más detalles, consulta los notebooks y [`machine-learning/README.md`](machine-learning/README.md).

## IA generativa: alcance del prototipo

Los notebooks de [`generative-ai/`](generative-ai/) documentan ensayos con modelos y prompts. **El notebook principal no genera por sí mismo un archivo de audio transformado:** en su implementación actual utiliza el nombre del archivo proporcionado y solicita una respuesta escrita a Gemini. Se incluye como experimento académico, no como sistema funcional de conversión de audio.

## Power BI

El equipo desarrolló un dashboard final en Power BI. El archivo `.pbix` original no se incluye en este paquete inicial porque supera el límite habitual de subida desde el navegador de GitHub. Queda pendiente incorporar capturas del dashboard y decidir una forma de distribuir el archivo si procede.

## Datos y reproducción

**Los datasets CSV/JSON no están incluidos en esta versión.** Los notebooks conservan código y salidas de la entrega académica, pero requieren los datos originales para ejecutarse de nuevo. La posibilidad de compartir los datasets se revisará antes de publicar el repositorio. No se ha realizado una validación integral de ejecución en un entorno limpio.

## Equipo y contribuciones

Proyecto realizado por **Alejandro López, Ana Pilar Uceda, Gema Valenzuela y Miriam del Hoyo**.

Según la memoria de la entrega, la participación de Alejandro se centró en el **EDA de listas y favoritos**, consultas de KPIs, preparación/selección de datos de entrenamiento y prueba, documentación y elaboración de indicadores del dashboard. La autoría de otras partes se conserva en los nombres de los notebooks y en los comentarios de las consultas SQL.

Este proyecto es un trabajo **académico en equipo**. Antes de hacer público el código compartido o incorporar datos, es necesario confirmar que el grupo y las condiciones del material del máster permiten su publicación.

## Estado

**Repositorio inicial para revisión.** Estructura y selección de archivos preparadas; pendiente comprobar la reproducibilidad, documentar posibles errores del esquema SQL, añadir capturas de Power BI y acordar la publicación del trabajo colaborativo.

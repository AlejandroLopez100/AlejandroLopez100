# RealRAG

### Retrieval-Augmented Generation | AI Document Assistant

## Descripción

RealRAG es una aplicación de inteligencia artificial generativa
desarrollada en Python que permite realizar consultas en lenguaje
natural sobre documentos PDF mediante una arquitectura RAG
(Retrieval-Augmented Generation).

El sistema recupera información relevante del documento y utiliza
un modelo de lenguaje para generar respuestas fundamentadas
en el contexto recuperado, incluyendo referencias a las fuentes.

## Objetivo

Desarrollar un sistema RAG modular, reutilizable y funcional,
aplicando conocimientos de inteligencia artificial generativa,
procesamiento de documentos y búsqueda semántica.

## Funcionalidades

- Carga y procesamiento de documentos PDF.
- División de documentos en fragmentos (chunks).
- Generación de embeddings.
- Almacenamiento vectorial persistente.
- Reutilización de la base vectorial.
- Recuperación de información mediante búsqueda semántica.
- Construcción dinámica del contexto y del prompt.
- Generación de respuestas mediante GPT-4o.
- Referencias al documento y páginas de origen.
- Identificación de consultas sin información suficiente.
- Interacción con el usuario mediante consola.

## Tecnologías

- Python 3.14.2
- LangChain
- OpenAI API
- GPT-4o
- OpenAI Embeddings
- ChromaDB
- PyPDF
- Python-dotenv

## Arquitectura

```mermaid
flowchart TD
    A[Documento PDF] --> B[Document Loading]
    B --> C[Chunking]
    C --> D[Embeddings]
    D --> E[(ChromaDB)]
    F[Pregunta del usuario] --> G[Semantic Search]
    E --> G
    G --> H[Context Construction]
    H --> I[Prompt Engineering]
    F --> I
    I --> J[GPT-4o]
    J --> K[Respuesta y fuentes]
```

## Instalación

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Configuración

Crear un archivo `.env` a partir de `.env.example`
e introducir una clave propia de OpenAI:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

La utilización de la API de OpenAI puede generar costes.

## Ejecución

Colocar el documento PDF de entrada en la carpeta del proyecto.
La versión actual utiliza el nombre `2-reglas_juego.pdf`.

Ejecutar:

```bash
python realrag_application.py
```

En la primera ejecución se genera la base vectorial.
En las siguientes ejecuciones se reutiliza la base existente.

Si se sustituye el documento, será necesario eliminar
la base vectorial anterior para volver a indexarlo.

## Ejemplo de funcionamiento

Pregunta:
¿Qué tarjetas utiliza el árbitro para amonestar
y expulsar a los futbolistas?

Respuesta:
El árbitro utiliza la tarjeta amarilla para amonestar
y la tarjeta roja para expulsar a los futbolistas.

Fuente:
2-reglas_juego.pdf, página 34.

## Alcance actual y hoja de ruta

La primera versión de RealRAG se centra en el desarrollo
y la validación funcional de un sistema RAG modular,
con persistencia vectorial e interacción mediante consola.

La calidad de las respuestas depende de la información
recuperada y de la interpretación del modelo de lenguaje.

### Próximas mejoras

- Interfaz web interactiva mediante Streamlit.
- Carga dinámica de documentos PDF.
- Visualización de las fuentes recuperadas.
- Evaluación sistemática de la calidad de las respuestas.
- Optimización de la recuperación semántica.

## Autor

Alejandro López Suárez

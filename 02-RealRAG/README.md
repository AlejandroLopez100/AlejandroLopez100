# RealRAG v2.0

**Asistente documental con inteligencia artificial generativa | Retrieval-Augmented Generation (RAG)**

RealRAG es una aplicación desarrollada en Python que permite consultar documentos PDF mediante lenguaje natural desde una interfaz web creada con Streamlit.

El sistema recupera fragmentos relevantes del documento mediante búsqueda semántica y los proporciona a un modelo de lenguaje para generar respuestas basadas en el contexto recuperado, con referencias al documento y a sus páginas.

## Objetivo del proyecto

RealRAG nace de un ejercicio práctico del Máster en Data Analytics & Data Science de Pontia, que he ampliado como proyecto personal de aprendizaje.

El objetivo es desarrollar un sistema RAG modular, reutilizable y funcional, mejorando la organización del código, la recuperación de información y la experiencia del usuario.

## Funcionalidades

- Carga dinámica de un documento PDF desde la interfaz web.
- Extracción de texto y división del documento en fragmentos (chunks).
- Generación de embeddings mediante OpenAI.
- Almacenamiento vectorial temporal con ChromaDB.
- Reutilización de la base vectorial durante las consultas al mismo documento.
- Recuperación de los cinco fragmentos más próximos mediante búsqueda semántica.
- Construcción dinámica del contexto y del prompt.
- Generación de respuestas mediante GPT-4o.
- Referencias al documento y a las páginas de origen generadas por el modelo.
- Instrucciones al modelo para indicar si la información disponible es insuficiente.
- Historial visual de preguntas y respuestas.
- Reinicio del historial y eliminación de la colección anterior al cambiar o retirar el PDF.
- Indicadores de procesamiento, número de páginas y número de chunks.
- Gestión básica de errores en el procesamiento de documentos y la generación de respuestas.

## Tecnologías

| Tecnología | Función |
| --- | --- |
| Python 3.14.2 | Lenguaje de programación utilizado durante el desarrollo |
| LangChain | Integración de los componentes RAG |
| OpenAI Embeddings | Representación vectorial de fragmentos y preguntas |
| ChromaDB | Almacenamiento vectorial y búsqueda semántica |
| OpenAI API / GPT-4o | Generación de respuestas |
| PyPDF | Extracción de texto de archivos PDF |
| cryptography | Soporte para el cifrado AES de determinados PDF |
| python-dotenv | Gestión de variables de entorno |
| Streamlit | Interfaz web y estado de la sesión |


## Demostración

Ejemplo de funcionamiento utilizando la Encuesta TIC
en los Hogares 2026 del Instituto Nacional de Estadística.

### Consulta documental

![Consulta documental](img/realrag-demo.png)

### Consulta sin información suficiente

![Información insuficiente](img/realrag-sin-informacion.png)


## Arquitectura

```mermaid
flowchart TD
    A["Usuario sube un PDF"] --> B["Extracción de texto"]
    B --> C["Chunking: 800 caracteres, solapamiento de 300"]
    C --> D["OpenAI Embeddings"]
    D --> E[("ChromaDB temporal")]
    F["Pregunta del usuario"] --> G["Búsqueda semántica"]
    E --> G
    G --> H["Recuperación de hasta 5 fragmentos"]
    H --> I["Construcción del contexto y del prompt"]
    F --> I
    I --> J["GPT-4o"]
    J --> K["Respuesta con referencias"]
    K --> L["Interfaz Streamlit"]
```

El procesamiento del PDF se realiza cuando se selecciona un documento diferente. La aplicación calcula un identificador a partir del nombre y del hash SHA-256 de su contenido para evitar generar de nuevo sus embeddings en cada consulta.

La base vectorial temporal se conserva en el estado de la sesión para reutilizarla mientras se consulta el mismo documento. La colección utiliza un identificador único y se elimina cuando el usuario cambia o retira el archivo.

## Organización del código

| Archivo | Responsabilidad |
| --- | --- |
| `realrag_application.py` | Motor RAG: carga de documentos, chunking, bases vectoriales, recuperación, contexto, prompt y generación de respuestas |
| `app.py` | Interfaz de Streamlit, carga de PDF, gestión de estado, historial y errores |
| `requirements.txt` | Dependencias del proyecto |
| `.env.example` | Plantilla para configurar la clave de la API |
| `.gitignore` | Exclusión de archivos locales y sensibles del control de versiones |

## Instalación

Desde la carpeta del proyecto, crear un entorno virtual:

```powershell
python -m venv .venv
```

Activarlo en Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
python -m pip install -r requirements.txt
```

## Configuración

Crear un archivo `.env` a partir de `.env.example` e introducir una clave propia de OpenAI:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

No publicar el archivo `.env` ni compartir la clave de la API. Las llamadas a OpenAI pueden generar costes. Los fragmentos necesarios para generar embeddings y las consultas con su contexto recuperado se envían a la API; evitar documentos con información confidencial si no se cuenta con autorización.

## Ejecución de la aplicación web

```powershell
python -m streamlit run app.py
```

Abrir la dirección local indicada en la terminal, después:

1. Seleccionar un archivo PDF en el menú lateral.
2. Esperar a que el documento se procese.
3. Introducir una pregunta en el chat.
4. Consultar la respuesta y comprobar las referencias indicadas.
5. Cambiar o retirar el archivo para comenzar una nueva consulta documental.

No es necesario disponer de un PDF concreto ni de una base vectorial persistente para utilizar la interfaz web.

## Versión original de consola (v1.0)

El motor RAG también puede ejecutarse directamente mediante:

    python realrag_application.py

Durante la creación de una nueva base vectorial, el usuario
puede seleccionar el documento PDF que desea consultar.
La base persistente se reutiliza en ejecuciones posteriores.

## Limitaciones actuales

- Procesamiento de un único documento PDF a la vez.
- Dependencia de la calidad del texto y del contexto recuperado.
- Historial de mensajes sin memoria conversacional.
- Dependencia de la API de OpenAI.

## Posibles mejoras

- Evaluación sistemática de la calidad de las respuestas.
- Optimización de la recuperación semántica.
- Visualización de los fragmentos utilizados como fuentes.
- Incorporación de memoria conversacional.
- Procesamiento de documentos escaneados mediante OCR.

## Limitaciones actuales

- La aplicación procesa un documento PDF a la vez y se centra en el texto extraíble; no incorpora OCR ni análisis especializado de imágenes, gráficos o tablas complejas.
- La calidad de las respuestas depende tanto del contenido recuperado como de la interpretación del modelo. Las referencias generadas no se verifican automáticamente y el modelo puede cometer errores.
- El historial conserva los mensajes en pantalla, pero las búsquedas y respuestas se generan de forma independiente para cada pregunta; no existe memoria conversacional real.
- El diseño temporal evita persistir intencionadamente los índices de la interfaz web en disco; no se ha implementado una gestión explícita de la limpieza de colecciones al cerrar la sesión.
- La validación realizada es funcional y manual; no existe todavía una evaluación cuantitativa sistemática de la recuperación y las respuestas.
- El proyecto está planteado como aplicación local de portfolio, no como servicio multiusuario desplegado en producción.

## Posibles mejoras

- Evaluación sistemática del rendimiento de recuperación y de la calidad de las respuestas.
- Optimización del tamaño de los chunks y de las estrategias de recuperación.
- Visualización de los fragmentos utilizados y verificación de las fuentes.
- Incorporación de memoria conversacional.
- Soporte de documentos escaneados mediante OCR.

## Autor

**Alejandro López Suárez**
# IA Remix en Vivo — IA generativa aplicada a la música

**Proyecto Júpiter | Máster en Data Analytics & Data Science | Trabajo académico colaborativo**

Este apartado de **Proyecto Júpiter** recoge la exploración de herramientas de inteligencia artificial generativa para **reinterpretar una canción en otro género musical**. El objetivo era conservar la identidad reconocible de la composición original y adaptar su arreglo al estilo elegido por el usuario.

Es una **prueba de concepto académica**, no una aplicación de generación musical lista para producción. Se documentan tanto los experimentos realizados como los límites reales de los notebooks publicados.

## 1. Contexto y problema

En Júpiter se trabajó con datos de una plataforma musical ficticia y se exploraron técnicas de análisis, Business Intelligence y Machine Learning, incluida la clasificación de géneros musicales.

**IA Remix en Vivo aborda una tarea diferente:** no clasificar una canción, sino estudiar cómo podría obtenerse una nueva interpretación musical en un género de destino. Por ejemplo, transformar una pieza de jazz en una versión de estilo clásico.

La propuesta se orientó a autores y titulares de derechos interesados en explorar versiones alternativas de sus propias obras. En una transformación satisfactoria, deberían mantenerse, en la medida de lo posible, la **melodía principal, la estructura y la letra original**, mientras se adaptan la instrumentación, el ritmo, las técnicas interpretativas, la dinámica, las texturas y la producción.

## 2. Objetivos del experimento

Se establecieron tres criterios cualitativos, por orden de prioridad:

1. **Reconocibilidad:** la nueva versión debe recordar a la canción original.
2. **Autenticidad del género objetivo:** el arreglo debe presentar características del estilo solicitado.
3. **Coherencia musical:** los cambios deben producir una interpretación consistente.

El género de destino se indica manualmente en las instrucciones. **Este experimento no incluye un clasificador del género de origen.**

## 3. Tecnologías empleadas

| Tecnología | Utilización en el proyecto |
| --- | --- |
| **Python y Google Colab** | Entorno de trabajo de los notebooks y carga de archivos WAV. |
| **Gemini 2.5 Flash y `google-genai`** | Prueba del prompt de transformación y llamada al modelo desde el notebook principal. |
| **ChatGPT y Mureka AI** | Comparación de propuestas de prompt y resultados de pruebas musicales. |
| **OpenAI API (`gpt-4o-transcribe`, `gpt-4o`)** | Transcripción y elaboración de fichas descriptivas en la prueba previa. |
| **LangChain (`langchain-openai`)** | Invocación de GPT-4o en la prueba previa. |
| **Librosa y NumPy** | Extracción exploratoria de características acústicas, como tempo y centroide espectral. |

**Importante:** OpenAI, LangChain y Librosa pertenecen a la investigación previa, **no al flujo seleccionado para la prueba final de prompt**. ChromaDB y otras librerías instaladas durante las prácticas no intervienen en esta transformación.

## 4. Archivos del repositorio

| Archivo | Contenido |
| --- | --- |
| [`transformacion_genero_musical.ipynb`](./transformacion_genero_musical.ipynb) | Prompt seleccionado, carga de un WAV en Colab y llamada a Gemini 2.5 Flash. |
| [`prueba_previa.ipynb`](./prueba_previa.ipynb) | Experimentos preliminares con transcripción, análisis de letra, JSON y características acústicas. |
| `README.md` | Explicación técnica, resultados, instrucciones y limitaciones del proyecto. |

No es necesario incluir un documento Word adicional: este README reúne el contexto y las conclusiones necesarios para entender los notebooks.

## 5. Experimento principal: transformación de género musical

### Planteamiento

El caso de referencia del informe es la canción **`jazz.00004.wav`**, con el género de destino **clásico**.

Se diseñaron dos partes del prompt:

- **System prompt:** asigna al modelo el papel de productor, arreglista e ingeniero de sonido. Además, pide no introducir géneros adicionales ni convertir la canción en una composición completamente distinta.
- **User prompt:** solicita mantener melodía y estructura; adaptar instrumentación, ritmo, interpretación, dinámica, texturas y producción; y conservar la letra cuando exista, sin inventarla si la canción es instrumental.

En el notebook principal se utiliza `gemini-2.5-flash` con una **temperatura de `0.8`**, tal como se planteó en el ejercicio.

### Qué hace realmente el notebook

1. Inicializa el cliente de Google Gen AI con `GOOGLE_API_KEY`.
2. Permite seleccionar un archivo WAV mediante `google.colab.files.upload()`.
3. Inserta **el nombre del archivo** en el texto del prompt.
4. Envía ese **prompt de texto** a Gemini con `generate_content()`.
5. Muestra `response.text`.

**Limitación técnica importante:** aunque el WAV se carga en Colab, **el código original no envía sus bytes como entrada a Gemini**. En la llamada se utiliza `contents=prompt`, donde únicamente aparece el nombre del archivo. Por eso **este notebook no genera ni guarda automáticamente un nuevo archivo de audio musical**. La prueba musical descrita y enlazada en la documentación académica no es reproducible de forma automática con este código tal como está.

Esta distinción es importante para describir fielmente el alcance de lo implementado.

## 6. Comparación de herramientas y prompts

Durante el trabajo se probaron formulaciones distintas. Los resultados siguientes son **valoraciones cualitativas recogidas en el informe académico**, no métricas obtenidas mediante una evaluación automatizada.

| Herramienta | Transformación explorada | Observaciones documentadas |
| --- | --- | --- |
| **ChatGPT** | Metal → clásico | Se elaboró un prompt detallado, pero la prueba no produjo directamente un archivo WAV transformado. |
| **Mureka AI, prompt largo** | Metal → clásico | Aparecieron elementos pop y una letra no presente en la canción original. |
| **Mureka AI, prompt simplificado** | Metal → clásico | Mejor identificación del género objetivo, pero menor semejanza con la original y ausencia de letra. |
| **Mureka AI, tercera prueba** | Pop → jazz | Resultado más próximo al jazz, aunque la canción no resultó plenamente reconocible. |
| **Gemini, prompt conciso** | Jazz → clásico | El informe lo identifica como el resultado más satisfactorio, al conservar una armonía próxima a la original y presentar rasgos clásicos. |

**Referencias a las pruebas compartidas en el trabajo original:**

- [Prueba de prompt con ChatGPT](https://chatgpt.com/share/6ac3e174-bbc0-83eb-ad72-a30908d7e9d8)
- [Mureka — primera prueba](https://www.mureka.ai/song-detail/WrgMeFhQemRceZv7P2a2WA?is_from_share=1)
- [Mureka — prompt simplificado](https://www.mureka.ai/song-detail/2q4F3oeEKe2z62JwvzbBRn?is_from_share=1)
- [Mureka — pop a jazz](https://www.mureka.ai/song-detail/7CQBYgEVKczdAz3rw7SH7Z?is_from_share=1)
- [Gemini — jazz a clásico](https://share.gemini.google/cGNyahrQk3XW)

Los enlaces corresponden a las pruebas históricas documentadas por el equipo. Su disponibilidad y el contenido de cada enlace pueden cambiar.

## 7. Investigación previa: `prueba_previa.ipynb`

Antes de seleccionar el prompt principal, se exploró si extraer información de una canción ayudaría a orientar su transformación. Se utilizó **`blues.00003.wav`** como ejemplo.

### A. Transcripción y análisis de la letra

- `gpt-4o-transcribe` transcribe el fragmento vocal.
- `gpt-4o`, invocado con `ChatOpenAI`, prepara una ficha JSON con **tema, emoción, energía y descripción**.
- A partir de esa ficha se solicita otra descripción estructurada del posible arreglo jazzístico: instrumentación, ritmo, voz y producción.

Estos JSON describen o proponen características musicales, **pero no generan una canción nueva**.

### B. Análisis acústico con Librosa

Se extraen algunas medidas de la señal:

- **Duración** del audio, en segundos.
- **Tempo estimado**, en pulsaciones por minuto (BPM).
- **Centroide espectral**, relacionado con la distribución del contenido espectral.
- **Tasa de cruces por cero** (*zero-crossing rate*).

Para el fragmento del informe se registraron aproximadamente **30,01 s**, **63,02 BPM**, **1.070,15** de centroide espectral y **0,03331** de tasa de cruces por cero.

Después se pidió a GPT-4o un JSON con una propuesta musical basada en esas características. Sin embargo, las cifras no permiten reconstruir la melodía original ni identificar de forma fiable toda su instrumentación. **Esta etapa se descartó del flujo final** porque no resolvía el objetivo principal: transformar la canción conservando su identidad.

## 8. Cómo consultar o ejecutar los notebooks

Los archivos se prepararon para **Google Colab**. Se pueden abrir desde GitHub y, para ejecutarlos, importarlos en Colab.

### Notebook principal

1. Abrir `transformacion_genero_musical.ipynb` en Google Colab.
2. Comprobar que está disponible la librería `google-genai` (la línea de instalación aparece comentada en el notebook original).
3. Configurar una clave válida de Google AI Studio. **No subir ninguna clave real a GitHub ni compartir copias del notebook que la contengan.**
4. Subir un WAV propio o con autorización de uso y ejecutar las celdas.
5. Revisar la respuesta textual de Gemini, teniendo presente la limitación descrita en el apartado 5.

### Prueba previa

1. Abrir `prueba_previa.ipynb` en Google Colab.
2. Configurar `OPENAI_API_KEY` como variable de entorno o secreto de Colab.
3. Disponer del archivo **`blues.00003.wav`** con ese nombre para las primeras celdas de transcripción.
4. Instalar las dependencias necesarias y ejecutar las celdas por orden.

Los notebooks reflejan el entorno de una práctica académica. **No se ha verificado aquí una ejecución completa con las APIs actuales**; la instalación de paquetes, la disponibilidad de los modelos o la ejecución en una sesión nueva de Colab pueden requerir ajustes. Las llamadas a las APIs pueden generar costes.

## 9. Conclusiones y aprendizajes

- **La longitud de un prompt no garantiza mejores resultados.** En las pruebas descritas, añadir más instrucciones no evitó cambios indeseados de género o de letra.
- **Las restricciones explícitas importan.** Se priorizó mantener la identidad musical y no introducir letras o estilos no solicitados.
- **La evaluación requiere escucha humana.** Reconocibilidad, autenticidad del género y coherencia musical no se midieron mediante una evaluación cuantitativa formal.
- **No toda extracción de información mejora una tarea generativa.** La transcripción y los JSON aportaron información descriptiva, pero se descartaron del planteamiento principal.
- **El código y la demostración deben distinguirse.** El notebook conserva la implementación académica de la llamada textual; los enlaces documentan pruebas realizadas con herramientas externas.

## 10. Alcance, seguridad y autoría

Este proyecto es **educativo y experimental**. No constituye una herramienta comercial de transformación de audio ni demuestra la generación automatizada de remixes WAV con el notebook publicado.

Para reutilizar audio o difundir versiones musicales deben respetarse los derechos de autor y las licencias correspondientes. No se incluyen grabaciones comerciales ni claves API en este README.

El trabajo forma parte del **Proyecto Júpiter, desarrollado en equipo durante el máster**. Las pruebas y conclusiones se presentan como resultados del proyecto colaborativo, sin atribuir a una sola persona el trabajo completo.

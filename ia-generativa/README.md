# IA generativa — IA Remix en Vivo (Proyecto Júpiter)

> Trabajo final de máster, proyecto colaborativo · Demostración académica · Python y modelos generativos

## Objetivo

Explorar cómo las herramientas de IA generativa pueden ayudar a **reinterpretar una canción en otro género musical**, conservando su identidad. Esta línea complementa el clasificador de géneros musicales de Júpiter, pero **no forma parte del modelo Random Forest**.

## Qué se hizo

- **Diseño y comparación de prompts:** pruebas documentadas con ChatGPT, Mureka AI y Gemini, buscando equilibrar la reconocibilidad del original, la adaptación al género de destino y la coherencia musical.
- **Propuesta final del experimento:** prueba *jazz → clásico* con un prompt breve, documentada como el resultado cualitativamente más satisfactorio del trabajo académico.
- **Prueba exploratoria descartada:** transcripción con OpenAI, análisis de letra y extracción de características con `librosa` (tempo, centroide espectral y tasa de cruces por cero). Esta etapa **no formó parte de la solución final**.

## Archivos

| Archivo | Contenido |
|---|---|
| `transformacion_genero_musical.ipynb` | **Versión corregida para GitHub:** carga un WAV autorizado, lo envía realmente a Gemini como entrada y obtiene una **propuesta textual de arreglo** para el género elegido. |
| `prueba_previa.ipynb` | Exploración descartada con OpenAI + LangChain + librosa. Las salidas de ejecución se han eliminado. |
| `informe-ia-generativa.pdf` | Informe original del proyecto: problema, prompts, pruebas comparadas, resultados y limitaciones. |
| `requirements.txt` | Bibliotecas necesarias para ambas pruebas. |

## Cómo probar el notebook principal (Google Colab)

1. Abre `transformacion_genero_musical.ipynb` en **Google Colab**.
2. Configura `GOOGLE_API_KEY` en **Secretos de Colab** o en las variables de entorno. No escribas la clave en el notebook.
3. Ejecuta las celdas y sube **un WAV propio o con permisos**.
4. El ejemplo solicita una reinterpretación al género **clásico** y devuelve una **descripción textual** del arreglo propuesto.

**Modelo histórico:** `gemini-2.5-flash`, utilizado en el trabajo original. La disponibilidad del modelo depende del servicio y la cuenta. Si no está accesible, configura `GEMINI_MODEL` con un modelo que acepte audio (verifica la compatibilidad antes de ejecutarlo). No se ha repetido aquí una ejecución real de la API.

## Hallazgo técnico y limitación importante

La versión original del notebook **seleccionaba un archivo WAV, pero no enviaba sus bytes a la API**: solo incorporaba el nombre del archivo al prompt. Esta versión corrige ese fallo mediante `types.Part.from_bytes(..., mime_type='audio/wav')`.

El modelo usado aquí devuelve **texto**, no un nuevo archivo de audio musical. Por tanto, este repositorio **no implementa un motor automático de remixes ni demuestra generación directa de un WAV mediante Gemini 2.5 Flash**. Las pruebas musicales históricas y sus enlaces se documentan en el informe; no se reproducen con estos notebooks.

## Resultados del informe original

Según la evaluación cualitativa del equipo, un prompt más largo no dio mejores resultados sistemáticos. En algunas pruebas con Mureka aparecieron cambios de letra, mezcla de géneros o pérdida de parecido; la prueba con Gemini obtuvo un mejor equilibrio entre armonía de origen y género objetivo. No se realizó una evaluación cuantitativa del audio generado.

## Seguridad, costes y autoría

- No se incluyen claves, archivos `.env`, audios de terceros ni archivos de salida generados.
- Las llamadas a Google y OpenAI pueden generar costes. Revisa los límites y la disponibilidad de los modelos antes de ejecutarlas.
- El trabajo original fue **colaborativo**. Los notebooks y la memoria se publican como parte de ese trabajo, sin atribuirse individualmente el desarrollo completo.
- La capacidad de reutilizar audios de referencia y los resultados compartidos depende de las licencias y derechos aplicables.

## Referencias

- [Documentación oficial de Gemini: uso de archivos y audio](https://ai.google.dev/gemini-api/docs/audio)
- [SDK oficial de Google Gen AI para Python](https://github.com/googleapis/python-genai)

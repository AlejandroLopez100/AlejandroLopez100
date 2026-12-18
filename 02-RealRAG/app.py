import streamlit as st
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from realrag_application import (
    cargar_documento,
    crear_chunks,
    crear_base_vectorial_temporal,
    recuperar_documentos,
    construir_contexto,
    construir_prompt,
    generar_respuesta
)

st.set_page_config(
    page_title="RealRAG | Asistente documental",
    page_icon="📄",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.title("RealRAG")

st.write("Asistente documental con inteligencia artificial.")

st.sidebar.header("Documentos")

archivo_pdf = st.sidebar.file_uploader(
    "Selecciona un documento PDF",
    type=["pdf"]
)

identificador_pdf = None

if archivo_pdf is not None:
    identificador_pdf = (
        archivo_pdf.name,
        sha256(archivo_pdf.getvalue()).hexdigest()
    )

if st.session_state.get("id_pdf") != identificador_pdf:

    st.session_state.mensajes = []

    if "db" in st.session_state:
        st.session_state.db.delete_collection()
        del st.session_state["db"]

    st.session_state.id_pdf = None

    if archivo_pdf is not None:

        with st.spinner("Procesando documento..."):

            try:

                with TemporaryDirectory() as carpeta_temporal:
                    ruta_pdf = Path(carpeta_temporal) / "documento.pdf"
                    ruta_pdf.write_bytes(archivo_pdf.getvalue())

                    paginas = cargar_documento(str(ruta_pdf))

                for pagina in paginas:
                    pagina.metadata["source"] = archivo_pdf.name

                chunks = crear_chunks(paginas)

                if not chunks:
                    st.warning("El documento no contiene texto legible.")
                    st.stop()

                st.session_state.db = crear_base_vectorial_temporal(chunks)
                st.session_state.num_paginas = len(paginas)
                st.session_state.num_chunks = len(chunks)
                st.session_state.id_pdf = identificador_pdf

                print("Base vectorial temporal creada")

            except Exception as error:
                st.error("No se ha podido procesar el documento.")
                print("Error de procesamiento:", type(error).__name__)
                st.stop()

if archivo_pdf is not None and "db" in st.session_state:

    st.sidebar.success(f"Documento procesado: {archivo_pdf.name}")
    st.sidebar.write(f"Número de páginas: {st.session_state.num_paginas}")
    st.sidebar.write(f"Número de chunks: {st.session_state.num_chunks}")
if "db" in st.session_state:

    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []

    for mensaje in st.session_state.mensajes:
        with st.chat_message(mensaje["role"]):
            st.write(mensaje["content"])

    pregunta = st.chat_input("Pregunta sobre tu documento")

    if pregunta and pregunta.strip():

        with st.chat_message("user"):
            st.write(pregunta)

        st.session_state.mensajes.append({
            "role": "user",
            "content": pregunta
        })

        with st.chat_message("assistant"):

            try:

                with st.spinner("Generando respuesta..."):

                    resultados = recuperar_documentos(
                        st.session_state.db, pregunta, k=5
                    )

                    contexto = construir_contexto(resultados)

                    prompt = construir_prompt(contexto, pregunta)

                    respuesta = generar_respuesta(prompt)

                st.write(respuesta)

            except Exception as error:
                respuesta = "No se ha podido generar la respuesta. Inténtalo de nuevo."
                st.error(respuesta)
                print("Error de generación:", type(error).__name__)

        st.session_state.mensajes.append({
            "role": "assistant",
            "content": respuesta
        })

else:
    st.info("Sube un documento PDF para comenzar.")
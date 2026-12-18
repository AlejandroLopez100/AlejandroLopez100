from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from uuid import uuid4

load_dotenv()


def cargar_documento(ruta_pdf):

    loader = PyPDFLoader(ruta_pdf)

    pages = loader.load()

    return pages


def crear_chunks(paginas):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=300,
        length_function=len,
        add_start_index=True
    )

    chunks = text_splitter.split_documents(paginas)

    return chunks

def crear_base_vectorial(chunks):

    embeddings = OpenAIEmbeddings()

    db = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory="chroma_nuevo"
    )

    return db

def crear_base_vectorial_temporal(chunks):

    embeddings = OpenAIEmbeddings()

    db = Chroma.from_documents(
        chunks,
        embeddings,
        collection_name=f"realrag_{uuid4().hex}"
    )

    return db

def cargar_base_vectorial():

    embeddings = OpenAIEmbeddings()

    db = Chroma(
        persist_directory="chroma_nuevo",
        embedding_function=embeddings
    )

    return db

def recuperar_documentos(db, pregunta, k=1):

    resultados = db.similarity_search_with_score(pregunta, k=k)

    return resultados

def construir_contexto(resultados):

    fragmentos = []

    for documento, score in resultados:

        fuente = documento.metadata["source"]

        pagina = documento.metadata["page"] + 1

        fragmento = f"Documento: {fuente}\nPágina: {pagina}\n{documento.page_content}"

        fragmentos.append(fragmento)

    contexto = "\n\n---\n\n".join(fragmentos)

    return contexto

def construir_prompt(contexto, pregunta):

    plantilla = """
    Eres un asistente especializado en responder preguntas
    a partir de documentos.

    Instrucciones:

    - Responde de forma clara, directa y precisa.
    - Utiliza únicamente la información del contexto.
    - Selecciona los fragmentos que respondan a la pregunta
      e ignora la información irrelevante.
    - Interpreta la pregunta según su significado habitual.
    - Combina información de diferentes fragmentos si es necesario.
    - No inventes información.
    - Si la respuesta no está en el contexto, indica que no
      dispones de información suficiente.
    - Cita el documento y las páginas que respaldan tu respuesta.

    Contexto:
    {contexto}

    Pregunta:
    {pregunta}
    """

    prompt_template = ChatPromptTemplate.from_template(plantilla)

    prompt = prompt_template.format(
        contexto=contexto,
        pregunta=pregunta
    )

    return prompt


def generar_respuesta(prompt):

    llm = ChatOpenAI(model="gpt-4o")

    respuesta = llm.invoke(prompt)

    return respuesta.content


def main():

    archivo_db = Path("chroma_nuevo") / "chroma.sqlite3"

    if archivo_db.is_file():
        db = cargar_base_vectorial()

        if db.get(limit=1)["ids"]:
            print("Base vectorial cargada correctamente")
        else:
            raise RuntimeError("La base no contiene documentos")

    else:
        ruta_pdf = input("Introduce la ruta o el nombre del PDF: ")
        paginas = cargar_documento(ruta_pdf)
        chunks = crear_chunks(paginas)
        db = crear_base_vectorial(chunks)

        print("Base vectorial creada correctamente")

    pregunta = input("Introduce tu pregunta: ")

    resultados = recuperar_documentos(db, pregunta, k=5)

    contexto = construir_contexto(resultados)

    prompt = construir_prompt(contexto, pregunta)

    respuesta = generar_respuesta(prompt)

    print("Pregunta:", pregunta)
    print("Respuesta:", respuesta)


if __name__ == "__main__":
    main()
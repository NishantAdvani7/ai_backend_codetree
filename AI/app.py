from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


loader=DirectoryLoader(
    "../study_pdf",
    glob="**/*.pdf",
    loader_cls=PyPDFLoader
)

document = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docssplit = splitter.split_documents(documents=document)


hem=HuggingFaceEmbeddings(model="BAAI/bge-base-en-v1.5")

db=Chroma.from_documents(
    docssplit,
    embedding=hem,
    persist_directory="./db"
)
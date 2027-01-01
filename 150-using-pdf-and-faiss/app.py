# -------------------------------Import Libraries--------------------------------
# Import necessary libraries
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_pymupdf4llm import PyMuPDF4LLMLoader
from langchain_text_splitters import CharacterTextSplitter
import os
import streamlit as st

# -------------------------------Environment Variables--------------------------------
# Set up environment variables for model names
embedded_model = os.getenv("EMBEDDING_MODEL_NAME")
llm_model_name = os.getenv("MODEL_NAME")
FILE_PATH = "pdf-files\sonic-sphere-manual.pdf"

# -------------------------------Document Loaderloader (Using PyMuPDF4LLMLoader)--------------------------------
# https://docs.langchain.com/oss/python/integrations/document_loaders#pdfs
# https://github.com/pymupdf/langchain-pymupdf4llm
loader = PyMuPDF4LLMLoader(file_path=FILE_PATH)
loaded_docs = loader.load()

#-------------------------------Text Splitter(Using CharacterTextSplitter)--------------------------------
# https://docs.langchain.com/oss/python/integrations/splitters#length-based
# https://reference.langchain.com/python/langchain-text-splitters/character/CharacterTextSplitter
text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
split_documents = text_splitter.split_documents(loaded_docs)

#-------------------------------Embeddings(Using OpenAIEmbeddings)--------------------------------
llm_embeddings = OpenAIEmbeddings(model=embedded_model)

#-------------------------------Vector Store(Using InMemoryVectorStore)--------------------------------
# Create a vector store from the documents
vector_store=FAISS.from_documents(documents=split_documents, embedding=llm_embeddings)

# -------------------------------Agent Creation--------------------------------
# Define the model name for the agent
@tool
def retrieve_info(query: str):
    """Retrieve information from the vector store based on the query."""
    results = vector_store.similarity_search(query=query, k=1)
    return results

# Create an agent with the specified model and tools
agent = create_agent(
    model=llm_model_name,
    tools=[retrieve_info]
)

# Invoke the agent with Streamlit UI
st.title("SonicSphere Electronics ")
input_prompt = st.text_input("Enter your Query:")

if st.button("Generate"):
    if input_prompt:
        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": input_prompt}]}
            )
            st.write("### Agents Response")
            st.write(result["messages"][-1].content_blocks)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")

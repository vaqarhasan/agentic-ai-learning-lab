# https://docs.langchain.com/oss/python/integrations/embeddings/openai#indexing-and-retrieval
# Import necessary libraries
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_docling.loader import DoclingLoader
import os

# Set up environment variables for model names
embedded_model = os.getenv("EMBEDDING_MODEL_NAME")
llm_model_name = os.getenv("MODEL_NAME")
llm_embeddings = OpenAIEmbeddings(model=embedded_model)
FILE_PATH = "data/sonic-sphere-manual.pdf"

# Define the documents to be used for retrieval
loader = DoclingLoader(file_path=FILE_PATH)
                       #export_type="ExportType.MARKDOWN")

docs = loader.load()


# Create a vector store from the documents
vector_store=FAISS.from_documents(documents=docs,embedding=llm_embeddings)

# Define the model name for the agent
@tool
def retrieve_info(query: str):
    """Retrieve information from the vector store based on the query."""
    results = vector_store.similarity_search(query=query, k=3)
    return results

# Define the input query for the agent
input_query = "Whats the Tagline of Sonic Sphere?"

# Create an agent with the specified model and tools
agent = create_agent(
    model=llm_model_name,
    tools=[retrieve_info]
)

# Invoke the agent with the input query and print the response
response = agent.invoke(
    {
        "messages":

        [
            {"role": "user", "content": input_query}
        ]
    }
)

print(f"Query: {input_query}",response)

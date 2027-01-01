# https://docs.langchain.com/oss/python/integrations/embeddings/openai#indexing-and-retrieval
# Import necessary libraries
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
import os

# Set up environment variables for model names
embedded_model = os.getenv("EMBEDDING_MODEL_NAME")
llm_model_name = os.getenv("MODEL_NAME")
llm_embeddings = OpenAIEmbeddings(model=embedded_model)

# Define the documents to be used for retrieval
docs=[
  {
    "id": "1",
    "text": "Wangudu Solutions is a software development company that specializes in creating innovative solutions and headquarters Located in Hyderabad, India"
  },
  {
    "id": "2",
    "text": "They offer a range of services including web development, mobile app development, and digital marketing"
  },
  {
    "id": "3",
    "text": "Their team of experienced professionals is dedicated to delivering high-quality products that meet the unique needs of their clients."
  }
]

# Create a vector store from the documents
texts = [d["text"] for d in docs]
vector_store=FAISS.from_texts(texts=texts,embedding=llm_embeddings)

# Define the model name for the agent
@tool
def retrieve_info(query: str):
    """Retrieve information from the vector store based on the query."""
    results = vector_store.similarity_search(query=query, k=3)
    return results

# Define the input query for the agent
input_query = "Where is Wangudu Solutions located?"
#input_query = "Which Year did Wangudu Solutions start its operations?"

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

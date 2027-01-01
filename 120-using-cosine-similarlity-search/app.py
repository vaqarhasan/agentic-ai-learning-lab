# Embeddings for Single Text
import os
from dotenv import load_dotenv

# Embeddings for Mutiple Text and Consine Similarlity Search
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from openai import OpenAI
from openai import OpenAI

load_dotenv('C:/myenv/.env')

text = "I Want to return a damaged Product"

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

text_response = client.embeddings.create(
    input=text, model="text-embedding-3-small"
)

sentences = ['The delivery was fast', 'Shipping arrived quickly', 'The soup was cold']
sentences_response = client.embeddings.create(input=sentences, model="text-embedding-3-small")

text_vectors=text_response.data[0].embedding
sentences_vectors=np.array([item.embedding for item in sentences_response.data])

print(text_vectors[::10])
print(cosine_similarity(sentences_vectors))
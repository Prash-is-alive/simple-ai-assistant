import os
import numpy

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def get_embedding(text:str):
    response = client.embeddings.create(
        model = os.getenv("EMBED_MODEL"),
        input = text
    )
    return response.data[0].embedding

def cosine_similarity(A,B):
    dot_product = numpy.dot(A,B)
    norm_a = numpy.linalg.norm(A)
    norm_b = numpy.linalg.norm(B)

    return dot_product / (norm_a * norm_b)


text1 = "Python is a programming language"
text2 = "Python is used to create AI"
text3 = "i love eating apple"

embedding1 = get_embedding(text1)
embedding2 = get_embedding(text2)
embedding3 = get_embedding(text3)

similiarity12 = cosine_similarity(embedding1,embedding2)
similiarity13 = cosine_similarity(embedding1,embedding3)
similiarity23 = cosine_similarity(embedding2,embedding3)

print(f"similiarity12: {similiarity12:.2f}")
print(f"similiarity13: {similiarity13:.2f}")
print(f"similiarity23: {similiarity23:.2f}")
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


response = client.embeddings.create(
    model = os.getenv("EMBED_MODEL"),
    input = ["I am a good person", "python is a nice programming language", "He is a good coder"]
)

for i, emb in enumerate(response.data):
    print(f"Embedding {i+1}: has {len(emb.embedding)} dimensions")
    # printing only the first 5 chars
    print(emb.embedding[:5])
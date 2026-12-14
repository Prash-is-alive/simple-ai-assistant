from dotenv import load_dotenv
import os, numpy,json

from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# embedding utilities

def get_embedding(text:str):
    response= client.embeddings.create(
        model=os.getenv("EMBED_MODEL"),
        input=text
    )

    return response.data[0].embedding

def cosine_similarity(A,B):
    dot_prod = numpy.dot(A,B)
    norm_a = numpy.linalg.norm(A)
    norm_b = numpy.linalg.norm(B)

    return dot_prod / (norm_a * norm_b)

# helper methods

def load_documents(folder):
    documents = []

    for file in os.listdir(folder):
        if not file.endswith(".txt"):
            continue

        path = os.path.join(folder, file)

        with open(path, "r", encoding="utf-8") as f:
            documents.append(
                {
                    "file_name":file,
                    "text":f.read()
                }
            )

    return documents

def append_embeddings(documents):
    for doc in documents:
        vector = get_embedding(doc["text"])
        doc["vector"] = vector

    return documents

def search(query,documents, top_k=3):
    query_embed = get_embedding(query)

    result = []

    for doc in documents:
        score = cosine_similarity(query_embed,doc["vector"])

        result.append(
            {
                "score":score,
                "filename":doc["file_name"],
                "size":f"{len(doc["text"])} words",
            }
        )

    result.sort(key= lambda rec:rec["score"], reverse=True)

    return result[:top_k]

# runner
user_query = input("query: ")

folder = os.getenv("KB_FOLDER")

documents = load_documents(folder)
documents = append_embeddings(documents)

results = search(user_query, documents)

print(json.dumps(results,indent=2))

from openai import OpenAI
from similarity import cosine_similarity

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

response = client.embeddings.create(
    model="nomic-embed-text",
    input="Python is a programming language.",
)

text1 = "Python is a programming language."

text2 = "Python is used for software development."

embedding = response.data[0].embedding

response1 = client.embeddings.create(
    model="nomic-embed-text",
    input=text1,
)

embedding1 = response1.data[0].embedding

response2 = client.embeddings.create(
    model="nomic-embed-text",
    input=text2,
)

embedding2 = response2.data[0].embedding

print(type(embedding))
print(len(embedding))
print(len(embedding1))

score = cosine_similarity(
    embedding1,
    embedding2
)

print(score)
from openai import OpenAI
from dotenv import load_dotenv
import os
from retriever import load_documents
from rag_embedding import create_embedding
from similarity import cosine_similarity

documents = load_documents()

document_embeddings = {}

for filename, content in documents.items():
    document_embeddings[filename] = create_embedding(content)



# Load configuration from the .env file
load_dotenv()

# Create a client that communicates with Ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("Welcome to the AI Chat Program!")
print("=" * 40)
 


while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the AI Chat Program. Goodbye!")
        break

    question_embedding = create_embedding(user_input)

    best_score = -1
    best_document = None

    for filename, embedding in document_embeddings.items():
        score = cosine_similarity(question_embedding, embedding)
        if score > best_score:
            best_score = score
            best_document = filename

    context = documents[best_document]
    #print(f"\nContext from {best_document}: {context}")
    prompt = f"""
    Answer the question using only the following information.
    Context: {context}
    Question: {user_input}"""

    # Send a question to the AI model
    response = client.chat.completions.create(
         model=os.getenv("MODEL"),
         messages=[
              {
                    "role": "user",
                   "content": prompt
             }
         ]
    )

    # Display the response
    print("\nAI: " + response.choices[0].message.content)

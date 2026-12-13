from openai import OpenAI
from dotenv import load_dotenv
import os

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
 
# Store the conversation history
messages = [{"role": "system", 
            "content": "You are a helpful teacher assistant. explain with examples and provide code snippets when possible."}]

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the AI Chat Program. Goodbye!")
        break
    
    # Save the user's message to the conversation history
    messages.append({"role": "user", "content": user_input})

    # Send a question to the AI model
    response = client.chat.completions.create(
         model=os.getenv("MODEL"),
         messages=messages
    )

    ai_reply = response.choices[0].message.content
    # Display the response
    print("\nAI: " + ai_reply)

    # Save the AI's reply to the conversation history
    messages.append({"role": "assistant", "content": ai_reply})

    # print("\n" + "--------------------- Conversation History ---------------------" )
    # for message in messages:
    #     print(f"{message['role'].capitalize()}: {message['content']}")
    # print("------------------------------------------------------------------") 

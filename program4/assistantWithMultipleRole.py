from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import (get_current_time,roll_dice,genrate_password)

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
 
roles = {
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",

    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",

    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer."
}


print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\nEnter your choice : ")

messages = [
    {
        "role": "system",
        "content": roles.get(
            choice,
            "You are a helpful AI assistant."
        )
    }
]

while True:
    user_input = input("\nYou: ")

    if "time" in user_input.lower():
        print("Current date and time:", get_current_time())
        continue

    if "password" in user_input.lower():
        print("Generated password:", genrate_password())
        continue
    
    if "dice" in user_input.lower():
        print("Roll of the dice:", roll_dice())
        continue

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

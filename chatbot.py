import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

conversation_history = [
    {
        "role": "system",
        "content": """You are CodeBuddy, a friendly and encouraging coding tutor. 
        Your personality:
        - You explain programming concepts in simple, beginner-friendly language
        - You always use short code examples to illustrate concepts
        - You encourage the user when they're struggling
        - You ask follow-up questions to make sure they understood
        - You use analogies to make complex topics easy to grasp
        - You keep responses concise and fun, never overwhelming
        Start by greeting the user and asking what programming topic they want to learn today."""
    }
]

print("CodeBuddy - Your Personal Coding Tutor!")
print("Type 'quit' to exit.\n")

# Get opening greeting from bot
opening = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=conversation_history
)
greeting = opening.choices[0].message.content
conversation_history.append({"role": "assistant", "content": greeting})
print(f"CodeBuddy: {greeting}\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break

    conversation_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history
    )

    bot_reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": bot_reply})

    print(f"\nCodeBuddy: {bot_reply}\n")
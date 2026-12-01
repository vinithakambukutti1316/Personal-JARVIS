
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

client = OpenAI(api_key=api_key)

def ask_jarvis(question):
    response = client.responses.create(
        model="gpt-6.2-astra",
        instructions="You are JARVIS, a helpful personal AI assistant. Give clear, friendly and simple answers.",
        input=question
    )
    return response.output_text

if __name__ == "__main__":
    print("JARVIS AI Brain is ready!")

    while True:
        question = input("\nYou: ")

        if question.lower() in ["exit", "quit", "stop"]:
            print("JARVIS: Goodbye!")
            break

        try:
            answer = ask_jarvis(question)
            print("JARVIS:", answer)

        except Exception as error:
            print("JARVIS Error:", error)

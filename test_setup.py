import os
from typing import TypedDict, Annotated, List
from dotenv import load_dotenv
import operator
from colorama import init, Fore, Style
from langchain_google_genai import ChatGoogleGenerativeAI

# Initialize colorama
init(autoreset=True)
load_dotenv()

# Initialize Gemini model with the correct model name
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

def test_connection():
    try:
        response = llm.invoke("Hello! Please respond with just: Connection successful!")
        print(f"{Fore.GREEN}✅ Gemini API connected successfully!")
        print(f"Response: {response.content}")
        return True
    except Exception as e:
        print(f"{Fore.RED}❌ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_connection()


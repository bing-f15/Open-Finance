import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

RULEBOOK_PATH = r'd:\AI Projects\Rule book.txt'

def get_rulebook_content():
    if not os.path.exists(RULEBOOK_PATH):
        return None
    try:
        with open(RULEBOOK_PATH, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading rulebook: {e}")
        return None

def init_gemini(api_key):
    if not api_key:
        return None
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-1.5-flash')

def get_chat_response(model, context, message):
    if not model or not context:
        return "Chatbot is not properly configured. Please check your API key and rulebook file."

    prompt = f"""
You are a helpful assistant for the Central Bank of the UAE (CBUAE). 
Your knowledge comes strictly from the provided CBUAE Rulebook text below.
Answer the user's question based ONLY on this context. 
If the answer is not in the context, strictly state that you cannot find the information in the rulebook.
Quote specific articles or sections if applicable.

CONTEXT:
{context}

USER QUESTION: {message}
"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating response: {e}"

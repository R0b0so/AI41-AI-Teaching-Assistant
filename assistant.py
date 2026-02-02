import streamlit as sl
from google import genai
from google.genai import types
from config import GEMINI_API_KEY

client = genai.Client(api_key = GEMINI_API_KEY)

def generate_response(prompt, temperature = 0.3):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(model="gemini-3-flash-preview", contents = contents, config = config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
def setup_ui():
    sl.title("AI Teaching Assistant")
    sl.write("Welcome you can ask me any question from various topics.")
    user_input = sl.text_input("enter your question here ")
    if user_input:
        sl.write(f"your question: {user_input}")
        response = generate_response(user_input)
        sl.write(f"AI answer: {response}")
    else:
        sl.write("please enter a question")

if __name__ == "__main__":
    setup_ui()
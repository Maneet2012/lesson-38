from google import generativeai as genai

import config

def initialize_gemini():
    genai.configure(api_key=config.GEMINI_API_KEY)

def generate_response(prompt):
    try:
        model=genai.GenerativeModel(model_name='gemini-1.5-flash')
        response=model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating response : {str(e)}"
initialize_gemini()
prompt=input("Enter your prompt:")

ans=generate_response(prompt)
print(ans)

from google import genai
import config
client=genai.Client(api_key=config.GEMINI_API_KEY)
def generate_response(prompt):
    response =client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )    
    return response.text
prompt=input("Enter your prompt:")
ans=generate_response(prompt)
print(ans)
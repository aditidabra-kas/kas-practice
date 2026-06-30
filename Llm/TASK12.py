from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Summarize: Apple iPhone 16 with A18 chip and 48MP camera."
)

print(response.text)
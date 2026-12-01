from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

respuesta = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Dame 5 slogans cortos para TiendaAndina, una tienda de zapatos.",
    config=types.GenerateContentConfig(temperature=1.5),
)
print(respuesta.text)
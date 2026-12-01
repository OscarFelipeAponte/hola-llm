from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client()
respuesta = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Un cliente pregunta si los tenis talla 38 vienen en color negro. Responde amable y corto como asistente de TiendaAndina."
)
print(respuesta.text)

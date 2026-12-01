from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client()

resena_1 = "El envío llegó ligero y de buena calidad"
resena_2 = "El zapato llegó con una talla que no era y el cambio fue demorado"
resena_3 = "Excelente atención por WhatsApp, me resolvieron todo en minutos"
prompt = f"""Resume en máximo 2 frases, sin títulos ni listas, estas reseñas de clientes de TiendaAndina y dime qué debemos mejorar:
1. {resena_1}
2. {resena_2}
3. {resena_3}"""
respuesta = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)
print(respuesta.text)

uso = respuesta.usage_metadata
print("Entrada:", uso.prompt_token_count)
print("Salida:", uso.candidates_token_count)
print("Total:", uso.total_token_count)


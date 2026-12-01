# hola-llm

Mi primer proyecto de AI Engineer: scripts en Python que usan la API de Gemini
para ayudar a una tienda ficticia, TiendaAndina.

## Qué hace
- `hola_gemini.py`: primera llamada a Gemini.
- `resumen_gemini.py`: resume reseñas de clientes en 2 frases y muestra los tokens usados.
- `slogans_gemini.py`: genera slogans y prueba el parámetro de temperatura.

## Cómo ejecutarlo
1. Instala los paquetes: `pip install google-genai python-dotenv`
2. Crea un archivo `.env` con tu propia clave: `GEMINI_API_KEY=tu_clave`
3. Ejecuta: `python resumen_gemini.py`

El archivo `.env` no se sube a GitHub (está en `.gitignore`).

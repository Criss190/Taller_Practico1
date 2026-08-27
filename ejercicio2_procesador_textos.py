import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
clave_api = os.getenv("GEMINI_API_KEY")

if not clave_api:
    raise ValueError("No se encontró GEMINI_API_KEY en el archivo .env")

client = genai.Client(api_key=clave_api)
MODELO = "gemini-3-flash-preview"

# Instrucción de sistema: el rol que debe asumir el modelo
INSTRUCCION_SISTEMA = "Eres un Editor Editorial de prestigio."


def procesar_articulo(texto, tarea):
    """Procesa un artículo según la tarea solicitada: 'resumir' o 'profesionalizar'."""
    if tarea == "resumir":
        prompt = f"Genera un resumen ejecutivo del siguiente texto:\n\n{texto}"
    elif tarea == "profesionalizar":
        prompt = f"Reescribe el siguiente texto con un tono formal y técnico:\n\n{texto}"
    else:
        return "❌ Tarea no reconocida. Usa 'resumir' o 'profesionalizar'."

    configuracion = types.GenerateContentConfig(
        system_instruction=INSTRUCCION_SISTEMA
    )

    try:
        response = client.models.generate_content(
            model=MODELO,
            contents=prompt,
            config=configuracion
        )
        return response.text
    except Exception as e:
        return f"❌ Ocurrió un error en la conexión: {e}"


if __name__ == "__main__":
    articulo = """
    la inteligencia artificial esta cambiando todo, las empresas la usan para
    hacer cosas mas rapido y ahorrar plata, mucha gente cree que en el futuro
    va a reemplazar varios trabajos pero tambien va a crear otros nuevos.
    """

    print("=== Resumir ===")
    print(procesar_articulo(articulo, "resumir"))

    print("\n=== Profesionalizar ===")
    print(procesar_articulo(articulo, "profesionalizar"))

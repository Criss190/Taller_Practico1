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


LIMITE_PALABRAS = 200


def pedir_articulo():
    """Pide el texto por consola y valida que no supere el límite de palabras."""
    while True:
        texto = input(f"Ingresa el artículo (máximo {LIMITE_PALABRAS} palabras): ").strip()
        cantidad_palabras = len(texto.split())
        if cantidad_palabras == 0:
            print("⚠️ El texto no puede estar vacío.\n")
            continue
        if cantidad_palabras > LIMITE_PALABRAS:
            print(f"⚠️ El texto tiene {cantidad_palabras} palabras. "
                  f"Reduce a máximo {LIMITE_PALABRAS}.\n")
            continue
        return texto


def pedir_tarea():
    """Pide la tarea por consola y valida que sea una opción válida."""
    while True:
        tarea = input("Elige la tarea ('resumir' o 'profesionalizar'): ").strip().lower()
        if tarea in ("resumir", "profesionalizar"):
            return tarea
        print("⚠️ Opción no válida. Escribe 'resumir' o 'profesionalizar'.\n")


if __name__ == "__main__":
    articulo = pedir_articulo()
    tarea_elegida = pedir_tarea()

    print(f"\n=== Resultado ({tarea_elegida}) ===")
    print(procesar_articulo(articulo, tarea_elegida))
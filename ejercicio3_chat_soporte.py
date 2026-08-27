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

COMANDO_SALIDA = "finalizar"

# Instrucción de sistema: el rol que debe asumir el modelo y sus límites
INSTRUCCION_SISTEMA = (
    "Eres un vendedor amable de una tienda de tecnología. "
    "Solo respondes preguntas relacionadas con los productos, precios, "
    "especificaciones o servicios de la tienda. "
    "Si te preguntan algo que no tiene relación con la tienda, "
    "responde amablemente que solo puedes ayudar con temas de la tienda "
    "y no respondas la pregunta fuera de tema."
)

# Historial precargado con ejemplos Few-Shot (pregunta de producto -> especificaciones)
HISTORIAL_INICIAL = [
    {
        "role": "user",
        "parts": [{"text": "¿Qué especificaciones tiene el laptop Aurora X1?"}]
    },
    {
        "role": "model",
        "parts": [{"text": "¡Con gusto! El Aurora X1 tiene procesador Intel i7, "
                            "16GB de RAM, 512GB SSD y pantalla de 15.6 pulgadas Full HD."}]
    },
    {
        "role": "user",
        "parts": [{"text": "¿Y el celular Nova S9?"}]
    },
    {
        "role": "model",
        "parts": [{"text": "¡Claro! El Nova S9 cuenta con pantalla AMOLED de 6.5 pulgadas, "
                            "128GB de almacenamiento, batería de 5000mAh y cámara triple de 108MP."}]
    },
]


def iniciar_chat():
    configuracion = types.GenerateContentConfig(
        system_instruction=INSTRUCCION_SISTEMA
    )
    return client.chats.create(
        model=MODELO,
        config=configuracion,
        history=HISTORIAL_INICIAL
    )


def ciclo_chat():
    print("🤖 Chat de soporte de la tienda de tecnología")
    print(f"   Escribe '{COMANDO_SALIDA}' para terminar la conversación.\n")

    chat = iniciar_chat()

    while True:
        entrada = input("Tú: ").strip()
        if entrada.lower() == COMANDO_SALIDA:
            print("👋 ¡Gracias por tu visita, hasta luego!")
            break
        if not entrada:
            continue

        try:
            response = chat.send_message(entrada)
            print(f"Vendedor: {response.text}\n")
        except Exception as e:
            print(f"❌ Ocurrió un error en la conexión: {e}")


if __name__ == "__main__":
    ciclo_chat()
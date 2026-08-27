# Taller Gemini API

Solución a los tres ejercicios del taller, usando la librería `google-genai`,
siguiendo el mismo estilo y patrones vistos en los archivos de clase (`main.py`,
`app_Text.py`, `app_Text2.py`, `app_Text3.py`, `ciclo_interactivo.py`).

## Instrucciones de ejecución del código

1. Clona el repositorio en tu editor de código.

2. Crea el entorno virtual ejecutando en la terminal:

   **Windows:**
   ```bash
   python -m venv venv
   ```

   **Linux / macOS:**
   ```bash
   python3 -m venv venv
   ```

3. Activa el entorno virtual en la terminal con:

   **Windows:**
   ```bash
   .\venv\Scripts\Activate
   ```

   **Linux / macOS:**
   ```bash
   source venv/bin/activate
   ```

4. **Selección del Intérprete en VS Code**
   Para que VS Code reconozca el entorno:
   - Presiona `Ctrl + Shift + P` para abrir la paleta de comandos.
   - Escribe `Python: Select Interpreter`.
   - Selecciona la opción que apunta a tu carpeta del entorno virtual (debería decir algo como `./venv/Scripts/python.exe` en Windows o `./venv/bin/python` en Linux/macOS).

5. Instala las librerías en tu terminal usando:

   **Windows:**
   ```bash
   pip install google-genai python-dotenv requests
   ```

   **Linux / macOS:**
   ```bash
   pip3 install google-genai python-dotenv requests
   ```

   Para actualizar pip usa:

   **Windows:**
   ```bash
   python.exe -m pip install --upgrade pip
   ```

   **Linux / macOS:**
   ```bash
   python3 -m pip install --upgrade pip
   ```

6. Crea una API key y guárdala con cuidado para su uso futuro.
   - Ingresa a [Google AI Studio](https://aistudio.google.com/) con tu cuenta de Google.
   - En el menú lateral izquierdo, haz clic en el botón **Get API key**.
   - Haz clic en la opción para crear una nueva API Key.
   - Ingresa un nombre para la API Key y asígnala a un proyecto. Si no tienes un proyecto creado, puedes crear uno desde esa misma opción.
   - Copia la clave y guárdala en un lugar seguro. **No compartas la API Key ni la publiques en el repositorio.**

7. Crea un archivo `.env` (puedes basarte en `.env.example`) y añade:

   ```
   GEMINI_API_KEY=Tu_Clave_Aqui
   ```

   Reemplaza `Tu_Clave_Aqui` por la API Key que obtuviste en Google AI Studio.

8. Ejecuta el archivo que quieras probar. Puedes usar **Run and Debug**, hacer clic derecho sobre el archivo y seleccionar **Run**, o usar el método de ejecución de tu preferencia. Para verificar que el entorno quedó bien configurado, ejecuta primero:

   **Windows:**
   ```bash
   python prueba_entorno.py
   ```

   **Linux / macOS:**
   ```bash
   python3 prueba_entorno.py
   ```

## Ejercicio 1 — Conexión y Petición Básica

Inicializa el cliente y le pide al modelo explicar la "Inferencia en IA" en
menos de 50 palabras.

**Windows:**
```bash
python ejercicio1_conexion_basica.py
```

**Linux / macOS:**
```bash
python3 ejercicio1_conexion_basica.py
```

## Ejercicio 2 — Procesador de Textos Inteligente

Define la función `procesar_articulo(texto, tarea)` con `system_instruction`
("Editor Editorial de prestigio"). Al ejecutar el archivo se muestra una
demostración de las dos tareas: `"resumir"` y `"profesionalizar"`.

**Windows:**
```bash
python ejercicio2_procesador_textos.py
```

**Linux / macOS:**
```bash
python3 ejercicio2_procesador_textos.py
```

## Ejercicio 3 — Chat de Soporte con Historial (Few-Shot)

Chat de una tienda de tecnología. Usa `system_instruction` para que el modelo
actúe como vendedor amable, y precarga el `history` con dos ejemplos
(pregunta sobre producto → respuesta con especificaciones). El ciclo termina
cuando el usuario escribe `finalizar`.

**Windows:**
```bash
python ejercicio3_chat_soporte.py
```

**Linux / macOS:**
```bash
python3 ejercicio3_chat_soporte.py
```
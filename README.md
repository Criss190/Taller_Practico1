# Taller Gemini API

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

7. Crea un archivo `.env`  y añade:

   ```
   GEMINI_API_KEY=Tu_Clave_Aqui
   ```

   Reemplaza `Tu_Clave_Aqui` por la API Key que obtuviste en Google AI Studio.

8. Ejecuta el archivo que quieras probar. Puedes usar **Run and Debug**, hacer clic derecho sobre el archivo y seleccionar **Run**, o usar el método de ejecución de tu preferencia.
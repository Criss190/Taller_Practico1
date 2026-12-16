# Gemini API Workshop — Applied AI Exercises

University workshop exploring the integration of generative AI in Python.

| Exercise | Purpose |
| --- | --- |
| [Basic connection](ejercicio1_conexion_basica.py) | Call the Gemini API |
| [Text processor](ejercicio2_procesador_textos.py) | Summarise or adapt user-provided text |
| [Support chat](ejercicio3_chat_soporte.py) | Interactive model conversation |

**Stack:** Python · Google Gen AI SDK · python-dotenv.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
python -m pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell use `.\\.venv\\Scripts\\Activate.ps1` and `Copy-Item .env.example .env`. Edit `.env` locally with your own Gemini API key. Do not commit this file.

Run an exercise with `python ejercicio1_conexion_basica.py`, `python ejercicio2_procesador_textos.py` or `python ejercicio3_chat_soporte.py`.

The `pruebas/` folder contains original coursework screenshots (not an automated test suite). Review evidence for accidental disclosure before sharing.

**Scope:** coursework, not a production service. Never submit personal data or credentials to a model. Dependency versions are not locked for these exercises.

# Agente IA de Registro de Tareas

Este agente recibe texto libre y devuelve un JSON estructurado con los campos necesarios para una tarea. Diseñado para integrarse con Sheets, Todoist o N8N.

## Endpoints
- POST `/agente/tarea`  
  Body: `{ "mensaje": "texto de la tarea" }`

## Despliegue en Railway
1. Subí este proyecto a un repositorio de GitHub.
2. En Railway, seleccioná "Deploy from GitHub".
3. Agregá tu clave de OpenAI como variable de entorno: `OPENAI_API_KEY`.
4. Railway detectará FastAPI y lo ejecutará automáticamente.
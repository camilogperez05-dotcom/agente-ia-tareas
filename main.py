from fastapi import FastAPI, Request
from pydantic import BaseModel
import openai
import os

app = FastAPI()

openai.api_key = os.getenv("OPENAI_API_KEY")

class TaskRequest(BaseModel):
    mensaje: str

@app.post("/agente/tarea")
async def procesar_tarea(req: TaskRequest):
    prompt_base = open("prompt.txt", "r", encoding="utf-8").read()
    full_prompt = f"{prompt_base.strip()}

Entrada:
{req.mensaje.strip()}"

    try:
        completion = openai.ChatCompletion.create(
            model="gpt-4-turbo",
            messages=[
                {"role": "system", "content": "Responde solo con el JSON solicitado."},
                {"role": "user", "content": full_prompt}
            ],
            temperature=0.3,
            max_tokens=300
        )
        return {"success": True, "respuesta": completion.choices[0].message.content.strip()}
    except Exception as e:
        return {"success": False, "error": str(e)}

from fastapi import FastAPI
from models import Student
from typing import List
import httpx

app = FastAPI()

@app.get("/students", response_model=List[Student])
async def get_students():
    url = "https://69465581ed253f51719dd78e.mockapi.io/get-students/students_data"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()
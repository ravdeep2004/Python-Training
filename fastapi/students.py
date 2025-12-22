from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

STUDENTS_API_URL = "https://69465581ed253f51719dd78e.mockapi.io/get-students/students_data"


@app.get("/students")
def get_students():
    try:
        response = requests.get(STUDENTS_API_URL)

        if response.status_code != 200:
            raise HTTPException(status_code=502, detail="Failed to fetch students data")

        return {
            "status": "success",
            "count": len(response.json()),
            "data": response.json()
        }

    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

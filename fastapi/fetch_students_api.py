
import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()

DATA_URL = "https://69465581ed253f51719dd78e.mockapi.io/get-students/students_data"

@app.get("/students")
def get_students():
    try:
        response = requests.get(DATA_URL)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch data: {str(e)}")

# For debugging/running directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

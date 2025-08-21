from fastapi import FastAPI

app = FastAPI()

@app.get("/home")
def index():
    return {'status': "running successfully"}
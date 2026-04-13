from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def greet():
    return {"greeting": "Hello World!"}
from fastapi import FastAPI

app = FastAPI()

# This endpoint remains unchanged from the previous version
@app.get("/")
async def greet():
    return {"greeting": "Hello World!"}

# New endpoint to greet a user by their name using a path parameter
@app.get("/greet/by-name/{username}")
async def greet_user_by_name(username: str):
    return {"greeting": f"Hello {username.capitalize()}!"}

# New endpoint to greet a user by their name and age using both path and query parameters
@app.get("/greet/by-name-and-age/{username}")
async def greet_user_by_name_and_age(username: str, age: int):
    if age < 0:
        return {"error": "Age cannot be negative"}
    return {"greeting": f"Hello {username.capitalize()}! You are {age} years old."}

# New endpoint to greet a user by their name, age, and city using both path and query parameters
@app.get("/greet/by-name-and-age-and-city/{username}")
async def greet_user_by_name_and_age_and_city(username: str, age: int, city: str):
    if age < 0:
        return {"error": "Age cannot be negative"}
    if not city:
        return {"error": "City cannot be empty"}

    return {"greeting": f"Hello {username.capitalize()}! You are {age} years old and live in {city.capitalize()}."}
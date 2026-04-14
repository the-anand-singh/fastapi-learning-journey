from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()


@app.get("/")
async def greet():
    """
    Root endpoint to verify that the API is running.
    """
    return {"greeting": "Hello World!"}


@app.get("/greet/{username}")
async def greet_user(
    username: str,
    age: Optional[int] = None,
    city: Optional[str] = None
):
    """
    Greets a user using a path parameter for identity and optional query parameters
    for additional attributes.

    Design decisions:
    - `username` is a path parameter (core resource identifier)
    - `age` and `city` are query parameters (optional modifiers)
    - Single endpoint avoids duplication and scales with additional parameters
    """

    # Normalize username for consistent formatting
    name = username.strip().capitalize()

    # Base greeting message
    message = f"Hello {name}!"

    # Validate age if provided
    if age is not None:
        if age < 0:
            # Proper HTTP error response for invalid input
            raise HTTPException(status_code=400, detail="Age cannot be negative")

    # Validate city if provided
    if city is not None:
        city_clean = city.strip()
        if city_clean == "":
            raise HTTPException(status_code=400, detail="City cannot be empty")
        city_clean = city_clean.capitalize()

    # Build conditional sentence
    if age is not None and city is not None:
        message += f" You are {age} years old and live in {city_clean}."
    elif age is not None:
        message += f" You are {age} years old."
    elif city is not None:
        message += f" You live in {city_clean}."

    return {"greeting": message}
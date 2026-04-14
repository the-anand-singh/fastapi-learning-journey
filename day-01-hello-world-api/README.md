# FastAPI Greeting Service

## Overview

This project is a minimal FastAPI application that exposes a single HTTP endpoint returning a JSON-based greeting message. It serves as a foundational template for building RESTful APIs using FastAPI.

FastAPI is a modern Python web framework designed for high performance, automatic validation, and seamless developer experience.

---

## Features

- Lightweight FastAPI application
- Asynchronous request handling
- Automatic OpenAPI (Swagger) documentation
- Simple and extensible structure

---

## Technology Stack

- Python 3.14
- FastAPI
- Uvicorn[standard] (ASGI server)

---

## Project Structure

```text
day-01-hello-world-api
├── greet.py       # Application entry point
└── README.md      # Project documentation
```

---

## Application Code

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def greet():
    return {"greeting": "Hello World!"}
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

- macOS/Linux:

```bash
source venv/bin/activate
```

- Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn
```

---

## Running the Application

Start the development server using Uvicorn:

```bash
uvicorn greet:app --reload
```

Parameters:

- `greet` refers to the filename (`greet.py`)
- `app` is the FastAPI application instance
- `--reload` enables auto-reload during development

The application will be available at:

```text/url
http://127.0.0.1:8000
```

---

## API Specification

### Endpoint: GET /

Returns a simple greeting message.

#### Response

```json
{
  "greeting": "Hello World!"
}
```

---

## API Documentation

FastAPI automatically generates interactive API documentation:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

These interfaces allow you to test endpoints directly from the browser.

---

## Development Notes

- The application uses asynchronous route handling (`async def`) for improved scalability.
- FastAPI automatically validates request and response schemas.
- Uvicorn serves as the ASGI server for handling concurrent requests.

---

## Extensibility

This project can be extended with:

- Additional endpoints (CRUD operations)
- Request validation using Pydantic models
- Database integration (PostgreSQL, MySQL, MongoDB)
- Authentication and authorization (JWT, OAuth2)
- Logging and monitoring
- Containerization using Docker
- CI/CD pipeline integration

---

## License

This project is provided as a basic template and can be used or modified as needed.

# FastAPI Learning Journey

## Overview

This repository documents my hands-on learning journey with FastAPI through daily, project-based implementations.  
The focus is on building practical APIs while developing a strong understanding of backend fundamentals, scalability, and real-world application design.

Each project is intentionally small and focused, with an emphasis on clarity, consistency, and progressive learning.

---

## Objectives

- Build a strong foundation in FastAPI and backend development
- Learn core HTTP methods and their usage in APIs
- Develop clean, production-oriented coding practices
- Prepare for building scalable systems and AI-powered backend services

---

## Learning Approach

- Daily project-based learning  
- Incremental complexity (from basics to advanced topics)  
- Focus on one concept at a time for clarity  
- Consistent structure across all projects  
- Compare multiple approaches where applicable  
- Document learnings and design decisions  

---

## Repository Structure

```
fastapi-learning-journey/
│
├── README.md
│
├── day-01-hello-world-api/
│   ├── greet.py
│   └── README.md
│
├── day-02-path-and-query-params/
│   ├── greet_v1_multiple_routes.py
│   ├── greet_v2_single_endpoint.py
│   └── README.md
│
├── day-03-post-method/
│   └── ...
│
├── day-04-put-method/
│   └── ...
│
├── day-05-delete-method/
│   └── ...
│
└── ...
```

Each folder represents one day and one focused concept.

---

## Progress Tracker

| Day | Topic | Project | Status |
|-----|------|--------|--------|
| 01  | FastAPI Basics | Hello World API | Completed |
| 02  | GET Method (Path & Query Params) | Parameterized Greeting API (v1 vs v2) | Completed |
| 03  | POST Method | TBD | Planned |
| 04  | PUT Method | TBD | Planned |
| 05  | DELETE Method | TBD | Planned |
| 06  | Request Validation (Pydantic) | TBD | Planned |

---

## Key Concepts Covered

This journey will progressively cover:

- FastAPI fundamentals  
- GET requests (path and query parameters)  
- POST requests (request body handling)  
- PUT requests (updating resources)  
- DELETE requests (removing resources)  
- Request validation with Pydantic  
- Dependency injection  
- Database integration  
- Authentication and authorization  
- Asynchronous programming  
- API design best practices  

---

## How to Run Projects

Navigate to a specific project folder and run:

```bash
uvicorn <filename>:app --reload
```

Example:

```bash
uvicorn greet:app --reload
```

Then open:

```
http://127.0.0.1:8000/docs
```

to access the interactive Swagger UI.

---

## Development Principles

- Keep implementations minimal but correct  
- Prefer clarity over cleverness  
- Focus on one concept at a time  
- Build incrementally and refactor when needed  
- Document learnings alongside code  

---

## Future Direction

This repository is a foundational step toward:

- Building production-grade backend systems  
- Integrating AI capabilities into APIs  
- Developing agent-based architectures  
- Designing scalable and maintainable services  

---

## Notes

This is an active learning repository.  
Structure and content will evolve as complexity increases.
# Day 02 - Path and Query Parameters

## Objective

Understand how to handle dynamic input in FastAPI using path and query parameters, and evaluate different API design approaches for scalability and maintainability.

---

## Overview

In this project, two different approaches were implemented to handle user input:

- **Version 1 (v1):** Multiple endpoints for different parameter combinations  
- **Version 2 (v2):** Single endpoint using path and query parameters  

The goal was not just to implement functionality, but to understand how FastAPI handles different types of parameters and how design choices impact scalability.

---

## Project Structure

```
day-02-path-and-query-params/
│
├── greet_v1_multiple_routes.py
├── greet_v2_single_endpoint.py
└── README.md
```

---

## How to Use Path and Query Parameters

### Path Parameters

Path parameters are used to identify a specific resource.  
They are part of the URL path.

In this project:

```
GET /greet/{username}
```

Example:

```
/greet/anand
```

Here:
- `username` is a path parameter  
- It is required  
- It becomes part of the function input  

---

### Query Parameters

Query parameters are used to pass optional data to the API.  
They are appended after `?` in the URL.

Format:

```
?key=value&key2=value2
```

Examples:

```
/greet/anand?age=30
/greet/anand?city=bangalore
/greet/anand?age=30&city=bangalore
```

Here:
- `age` and `city` are query parameters  
- They are optional  
- Multiple query parameters are separated using `&`  

---

### Combined Usage

Path and query parameters are often used together:

```
/greet/anand?age=30&city=bangalore
```

- `anand` → path parameter (resource identifier)  
- `age`, `city` → query parameters (additional data)  

---

### FastAPI Mapping

FastAPI automatically maps:

- Path parameters → function arguments without default values  
- Query parameters → function arguments with default values  

Example:

```python
@app.get("/greet/{username}")
async def greet_user(username: str, age: int = None, city: str = None):
```

- `username` → path parameter (required)  
- `age`, `city` → query parameters (optional)  

---

### Key Takeaways

- Use path parameters for required identifiers  
- Use query parameters for optional inputs  
- Query parameters always start with `?`  
- Multiple query parameters are separated by `&`  

---

## Approach 1 - Multiple Endpoints (v1)

### Description

This approach defines separate endpoints for each combination of inputs.

### Endpoints

```
GET /greet/by-name/{username}
GET /greet/by-name-and-age/{username}?age=30
GET /greet/by-name-and-age-and-city/{username}?age=30&city=bangalore
```

### Example

```
/greet/by-name/anand
/greet/by-name-and-age/anand?age=30
/greet/by-name-and-age-and-city/anand?age=30&city=bangalore
```

### Pros

- Easy to understand initially  
- Explicit route definitions  

### Cons

- Not scalable as parameters increase  
- Leads to endpoint duplication  
- Repeated validation logic  
- Verbose and harder-to-maintain URLs  

---

## Approach 2 - Single Endpoint with Parameters (v2)

### Description

This approach uses a single endpoint with a path parameter and optional query parameters.

### Endpoint

```
GET /greet/{username}
```

### Example

```
/greet/anand
/greet/anand?age=30
/greet/anand?city=bangalore
/greet/anand?age=30&city=bangalore
```

### Pros

- Scalable and extensible  
- Cleaner API design  
- Centralized validation logic  
- Aligns with real-world API practices  

### Cons

- Slightly more logic in one place  

---

## Comparison

| Aspect            | Multiple Endpoints (v1) | Single Endpoint (v2) |
|------------------|------------------------|---------------------|
| Scalability      | Poor                   | High                |
| Flexibility      | Low                    | High                |
| Maintainability  | Low                    | High                |
| Code Duplication | High                   | Low                 |
| Industry Practice| Rare                   | Standard            |

---

## Key Learnings

- Path parameters represent required resource identifiers  
- Query parameters handle optional inputs  
- Creating endpoints for each variation leads to rapid growth in API surface area  
- A single parameterized endpoint is more maintainable and scalable  

---

## Conclusion

The multiple-endpoint approach works for simple scenarios but does not scale well.

The single-endpoint approach using path and query parameters provides a cleaner, more flexible, and maintainable solution.

---

## Next Steps

- Introduce request validation using Pydantic  
- Improve structured input and response handling  
- Explore dependency injection in FastAPI  

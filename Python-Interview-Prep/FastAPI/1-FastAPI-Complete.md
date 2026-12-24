# FastAPI Interview Guide

## Beginner

- FastAPI is an ASGI framework built around Python type hints.
- `FastAPI()` creates an application.
- Route decorators map HTTP methods and paths to functions.
- Path parameters, query parameters, headers, cookies, and request bodies are declared in signatures.
- Pydantic validates and parses request data and serializes response data.
- `status_code`, `response_model`, `HTTPException`, and `JSONResponse` control responses.
- OpenAPI/Swagger and ReDoc are generated from routes and models.

## Intermediate

### Sync vs async

Use `async def` for async libraries and non-blocking I/O. Use normal `def` for blocking or CPU-heavy work that can be run safely through FastAPI's thread pool. Do not put blocking calls directly inside `async def`.

### Dependency injection

Dependencies are reusable for database sessions, authentication, authorization, configuration, and test overrides.

```python
from fastapi import Depends


def get_settings():
    return {"environment": "dev"}


@app.get("/config")
def config(settings=Depends(get_settings)):
    return settings
```

Dependencies can yield resources and perform cleanup.

### Authentication and authorization

- Authentication verifies identity.
- Authorization verifies permission.
- OAuth2 password/JWT flows are concepts; password flow is less suitable for modern third-party/browser flows than standards appropriate to the client.
- Never store plaintext passwords. Use a vetted password hasher and secure, rotating signing secrets.
- Enforce authorization server-side for every protected operation.

### Database

State session lifetime carefully. A typical web request can own a short-lived SQLAlchemy session and a unit-of-work transaction. Validate migration strategy and connection pool settings for deployment.

### Middleware

Middleware executes before and after a request. Use for CORS, request IDs, logging, metrics, and limits. Be precise about ordering and avoid putting security-critical authorization only in broad middleware.

## Advanced

- ASGI servers run an application and manage workers/processes.
- Scaling state should generally move to databases/caches/queues rather than local memory.
- Background tasks are not durable job queues.
- Use Celery, RQ, or another broker-backed system for retries, durable work, and distributed scheduling.
- Add structured logs, correlation/request IDs, metrics, tracing, and health/readiness endpoints.
- Configure limits, timeouts, and retries; avoid retry storms.
- Test routes with TestClient/httpx, dependency overrides, and real or disposable databases.
- Containerize and run non-root where appropriate.
- Production concern: secrets, HTTPS termination, CORS, CSRF where cookie auth applies, rate limiting, schema compatibility, and observability.

## Frequently asked FastAPI questions

**How does Pydantic validation differ from normal Python type hints?**  
Hints are primarily for tooling and, in FastAPI/Pydantic, validation and parsing are runtime.

**What is ASGI?**  
An asynchronous server/application interface for Python web applications.

**When should you use `response_model`?**  
To document and filter/serialize a response shape independent of internal objects.

**What happens if a sync dependency or endpoint performs CPU work?**  
It may block worker resources. Define whether it should run in a thread or process and measure before choosing.

**How do you test?**  
Use an ASGI test client, dependency overrides, temporary state/database, and assertions for status, body, headers, and side effects.

**How does FastAPI dependency cleanup work?**  
Use a dependency with `yield`; FastAPI runs teardown code after the request or when scope closes.


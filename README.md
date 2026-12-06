# Asynchronous Python & HTTPX

A practical Python project demonstrating asynchronous programming, concurrent HTTP requests, and efficient HTTP client management using `asyncio` and `httpx`.

## Features

- Asynchronous programming with `async` and `await`.
- Sequential and concurrent execution using `asyncio.gather()`.
- Task scheduling and dependency management with `asyncio.create_task()`.
- Asynchronous HTTP requests to a public REST API.
- Shared HTTP client and connection pooling.
- HTTP status checking, JSON parsing, and timeout configuration.
- Execution time measurement using `time.perf_counter()`.

## Tech Stack

- Python 3
- asyncio
- HTTPX
- JSONPlaceholder REST API

## Getting Started

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the dependency:

```bash
python -m pip install httpx
```

## Usage

Run the concurrent HTTP example:

```bash
python http_concurrent.py
```

The application retrieves user information and posts concurrently from JSONPlaceholder using a shared asynchronous HTTP client.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/users/1` | Retrieve user information |
| GET | `/posts?userId=1` | Retrieve the user's posts |

### Expected Output

```text
User: Leanne Graham
Number of posts: 10
Execution time: ... seconds
```

Execution time varies depending on network latency and server availability.

## Key Engineering Concepts

- **Concurrency:** Independent I/O operations can overlap their waiting periods, reducing total execution time.
- **Task dependencies:** Operations that require another operation's result must respect the dependency order.
- **Dependency injection:** HTTP clients are passed into functions rather than instantiated separately inside each function.
- **Resource management:** An asynchronous context manager ensures that the HTTP client is properly closed.
- **Connection pooling:** A shared client enables connection reuse and centralized configuration.
- **HTTP reliability:** Status checking and timeouts help detect unsuccessful requests and limit network waiting.

## Next Steps

- Build REST endpoints using FastAPI.
- Implement request and response validation with Pydantic.
- Integrate asynchronous external API calls into a backend service.
- Implement streaming responses and Server-Sent Events (SSE).
- Add automated tests and error handling.

## Project Context

Part of a hands-on AI engineering learning journey focused on building reliable asynchronous backend services and preparing for LLM API integrations.

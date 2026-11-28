# Async and web services

- Use async where the workload or framework warrants concurrent I/O. Identify blocking library calls before adding async wrappers. Use an asynchronous client or bounded offloading where appropriate. Keep CPU-intensive or durable jobs in a process or worker suited to the workload.
- Scope task lifetime to its owner. Use `asyncio.TaskGroup` where the supported interpreter and desired failure semantics fit. Set timeouts at useful boundaries, bound concurrency with a semaphore or worker pool, and release resources on cancellation. Preserve cancellation after cleanup. Verify timeout and sibling failure behavior deliberately.
- For FastAPI, follow the installed FastAPI and Pydantic versions. Define input and response schemas at the boundary. Keep auth, dependency lifetimes, and database session ownership explicit. Match the handler strategy to the driver and I/O model. Use database migrations and test transaction behavior. Never share one mutable async session across concurrent tasks.
- For Django, follow the established app boundaries, ORM, migrations, settings, and request model. Verify version-specific async ORM and transaction support before mixing sync and async work. Check the real ASGI or WSGI deployment when lifecycle or concurrency affects the change.
- Validate status codes, authorization, response shape, timeout and failure behavior, and database side effects through the appropriate application test client or integration harness. Treat in-process background callbacks and durable job delivery as different execution contracts.

Official references [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html), [FastAPI concurrency](https://fastapi.tiangolo.com/async/), and [Django documentation](https://docs.djangoproject.com/).

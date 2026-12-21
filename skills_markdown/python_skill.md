This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where comments have been removed, line numbers have been added, content has been formatted for parsing in markdown style.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching these patterns are excluded: *.test.ts, docs/**, *.test.ts, docs/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Code comments have been removed from supported file types
- Line numbers have been added to the beginning of each line
- Content has been formatted for parsing in markdown style
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
guides/
  async-python-patterns/
    resources/
      implementation-playbook.md
    GUIDE.md
  n8n-code-python/
    GUIDE.md
  python/
    GUIDE.md
  python-development-python-scaffold/
    GUIDE.md
  python-fastapi-development/
    resources/
      TEMPLATE.md
    GUIDE.md
  python-packaging/
    resources/
      implementation-playbook.md
    GUIDE.md
  python-patterns/
    GUIDE.md
  python-performance-optimization/
    resources/
      implementation-playbook.md
    GUIDE.md
  python-pptx-generator/
    GUIDE.md
  python-pro/
    GUIDE.md
  python-testing-patterns/
    resources/
      implementation-playbook.md
    GUIDE.md
  temporal-python-pro/
    GUIDE.md
  temporal-python-testing/
    resources/
      integration-testing.md
      local-setup.md
      replay-testing.md
      unit-testing.md
    GUIDE.md
references/
  async-and-web-services.md
  error-analysis-and-resolution.md
  language-and-design.md
  projects-and-packaging.md
  specialized-runtimes.md
  testing-and-performance.md
README.md
SKILL.md
````

# Files

## File: guides/async-python-patterns/resources/implementation-playbook.md
````markdown
  1: # Async Python Patterns Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: ## Core Concepts
  6: 
  7: ### 1. Event Loop
  8: The event loop is the heart of asyncio, managing and scheduling asynchronous tasks.
  9: 
 10: **Key characteristics:**
 11: - Single-threaded cooperative multitasking
 12: - Schedules coroutines for execution
 13: - Handles I/O operations without blocking
 14: - Manages callbacks and futures
 15: 
 16: ### 2. Coroutines
 17: Functions defined with `async def` that can be paused and resumed.
 18: 
 19: **Syntax:**
 20: ```python
 21: async def my_coroutine():
 22:     result = await some_async_operation()
 23:     return result
 24: ```
 25: 
 26: ### 3. Tasks
 27: Scheduled coroutines that run concurrently on the event loop.
 28: 
 29: ### 4. Futures
 30: Low-level objects representing eventual results of async operations.
 31: 
 32: ### 5. Async Context Managers
 33: Resources that support `async with` for proper cleanup.
 34: 
 35: ### 6. Async Iterators
 36: Objects that support `async for` for iterating over async data sources.
 37: 
 38: ## Quick Start
 39: 
 40: ```python
 41: import asyncio
 42: 
 43: async def main():
 44:     print("Hello")
 45:     await asyncio.sleep(1)
 46:     print("World")
 47: 
 48: # Python 3.7+
 49: asyncio.run(main())
 50: ```
 51: 
 52: ## Fundamental Patterns
 53: 
 54: ### Pattern 1: Basic Async/Await
 55: 
 56: ```python
 57: import asyncio
 58: 
 59: async def fetch_data(url: str) -> dict:
 60:     """Fetch data from URL asynchronously."""
 61:     await asyncio.sleep(1)  # Simulate I/O
 62:     return {"url": url, "data": "result"}
 63: 
 64: async def main():
 65:     result = await fetch_data("https://api.example.com")
 66:     print(result)
 67: 
 68: asyncio.run(main())
 69: ```
 70: 
 71: ### Pattern 2: Concurrent Execution with gather()
 72: 
 73: ```python
 74: import asyncio
 75: from typing import List
 76: 
 77: async def fetch_user(user_id: int) -> dict:
 78:     """Fetch user data."""
 79:     await asyncio.sleep(0.5)
 80:     return {"id": user_id, "name": f"User {user_id}"}
 81: 
 82: async def fetch_all_users(user_ids: List[int]) -> List[dict]:
 83:     """Fetch multiple users concurrently."""
 84:     tasks = [fetch_user(uid) for uid in user_ids]
 85:     results = await asyncio.gather(*tasks)
 86:     return results
 87: 
 88: async def main():
 89:     user_ids = [1, 2, 3, 4, 5]
 90:     users = await fetch_all_users(user_ids)
 91:     print(f"Fetched {len(users)} users")
 92: 
 93: asyncio.run(main())
 94: ```
 95: 
 96: ### Pattern 3: Task Creation and Management
 97: 
 98: ```python
 99: import asyncio
100: 
101: async def background_task(name: str, delay: int):
102:     """Long-running background task."""
103:     print(f"{name} started")
104:     await asyncio.sleep(delay)
105:     print(f"{name} completed")
106:     return f"Result from {name}"
107: 
108: async def main():
109:     # Create tasks
110:     task1 = asyncio.create_task(background_task("Task 1", 2))
111:     task2 = asyncio.create_task(background_task("Task 2", 1))
112: 
113:     # Do other work
114:     print("Main: doing other work")
115:     await asyncio.sleep(0.5)
116: 
117:     # Wait for tasks
118:     result1 = await task1
119:     result2 = await task2
120: 
121:     print(f"Results: {result1}, {result2}")
122: 
123: asyncio.run(main())
124: ```
125: 
126: ### Pattern 4: Error Handling in Async Code
127: 
128: ```python
129: import asyncio
130: from typing import List, Optional
131: 
132: async def risky_operation(item_id: int) -> dict:
133:     """Operation that might fail."""
134:     await asyncio.sleep(0.1)
135:     if item_id % 3 == 0:
136:         raise ValueError(f"Item {item_id} failed")
137:     return {"id": item_id, "status": "success"}
138: 
139: async def safe_operation(item_id: int) -> Optional[dict]:
140:     """Wrapper with error handling."""
141:     try:
142:         return await risky_operation(item_id)
143:     except ValueError as e:
144:         print(f"Error: {e}")
145:         return None
146: 
147: async def process_items(item_ids: List[int]):
148:     """Process multiple items with error handling."""
149:     tasks = [safe_operation(iid) for iid in item_ids]
150:     results = await asyncio.gather(*tasks, return_exceptions=True)
151: 
152:     # Filter out failures
153:     successful = [r for r in results if r is not None and not isinstance(r, Exception)]
154:     failed = [r for r in results if isinstance(r, Exception)]
155: 
156:     print(f"Success: {len(successful)}, Failed: {len(failed)}")
157:     return successful
158: 
159: asyncio.run(process_items([1, 2, 3, 4, 5, 6]))
160: ```
161: 
162: ### Pattern 5: Timeout Handling
163: 
164: ```python
165: import asyncio
166: 
167: async def slow_operation(delay: int) -> str:
168:     """Operation that takes time."""
169:     await asyncio.sleep(delay)
170:     return f"Completed after {delay}s"
171: 
172: async def with_timeout():
173:     """Execute operation with timeout."""
174:     try:
175:         result = await asyncio.wait_for(slow_operation(5), timeout=2.0)
176:         print(result)
177:     except asyncio.TimeoutError:
178:         print("Operation timed out")
179: 
180: asyncio.run(with_timeout())
181: ```
182: 
183: ## Advanced Patterns
184: 
185: ### Pattern 6: Async Context Managers
186: 
187: ```python
188: import asyncio
189: from typing import Optional
190: 
191: class AsyncDatabaseConnection:
192:     """Async database connection context manager."""
193: 
194:     def __init__(self, dsn: str):
195:         self.dsn = dsn
196:         self.connection: Optional[object] = None
197: 
198:     async def __aenter__(self):
199:         print("Opening connection")
200:         await asyncio.sleep(0.1)  # Simulate connection
201:         self.connection = {"dsn": self.dsn, "connected": True}
202:         return self.connection
203: 
204:     async def __aexit__(self, exc_type, exc_val, exc_tb):
205:         print("Closing connection")
206:         await asyncio.sleep(0.1)  # Simulate cleanup
207:         self.connection = None
208: 
209: async def query_database():
210:     """Use async context manager."""
211:     async with AsyncDatabaseConnection("postgresql://localhost") as conn:
212:         print(f"Using connection: {conn}")
213:         await asyncio.sleep(0.2)  # Simulate query
214:         return {"rows": 10}
215: 
216: asyncio.run(query_database())
217: ```
218: 
219: ### Pattern 7: Async Iterators and Generators
220: 
221: ```python
222: import asyncio
223: from typing import AsyncIterator
224: 
225: async def async_range(start: int, end: int, delay: float = 0.1) -> AsyncIterator[int]:
226:     """Async generator that yields numbers with delay."""
227:     for i in range(start, end):
228:         await asyncio.sleep(delay)
229:         yield i
230: 
231: async def fetch_pages(url: str, max_pages: int) -> AsyncIterator[dict]:
232:     """Fetch paginated data asynchronously."""
233:     for page in range(1, max_pages + 1):
234:         await asyncio.sleep(0.2)  # Simulate API call
235:         yield {
236:             "page": page,
237:             "url": f"{url}?page={page}",
238:             "data": [f"item_{page}_{i}" for i in range(5)]
239:         }
240: 
241: async def consume_async_iterator():
242:     """Consume async iterator."""
243:     async for number in async_range(1, 5):
244:         print(f"Number: {number}")
245: 
246:     print("\nFetching pages:")
247:     async for page_data in fetch_pages("https://api.example.com/items", 3):
248:         print(f"Page {page_data['page']}: {len(page_data['data'])} items")
249: 
250: asyncio.run(consume_async_iterator())
251: ```
252: 
253: ### Pattern 8: Producer-Consumer Pattern
254: 
255: ```python
256: import asyncio
257: from asyncio import Queue
258: from typing import Optional
259: 
260: async def producer(queue: Queue, producer_id: int, num_items: int):
261:     """Produce items and put them in queue."""
262:     for i in range(num_items):
263:         item = f"Item-{producer_id}-{i}"
264:         await queue.put(item)
265:         print(f"Producer {producer_id} produced: {item}")
266:         await asyncio.sleep(0.1)
267:     await queue.put(None)  # Signal completion
268: 
269: async def consumer(queue: Queue, consumer_id: int):
270:     """Consume items from queue."""
271:     while True:
272:         item = await queue.get()
273:         if item is None:
274:             queue.task_done()
275:             break
276: 
277:         print(f"Consumer {consumer_id} processing: {item}")
278:         await asyncio.sleep(0.2)  # Simulate work
279:         queue.task_done()
280: 
281: async def producer_consumer_example():
282:     """Run producer-consumer pattern."""
283:     queue = Queue(maxsize=10)
284: 
285:     # Create tasks
286:     producers = [
287:         asyncio.create_task(producer(queue, i, 5))
288:         for i in range(2)
289:     ]
290: 
291:     consumers = [
292:         asyncio.create_task(consumer(queue, i))
293:         for i in range(3)
294:     ]
295: 
296:     # Wait for producers
297:     await asyncio.gather(*producers)
298: 
299:     # Wait for queue to be empty
300:     await queue.join()
301: 
302:     # Cancel consumers
303:     for c in consumers:
304:         c.cancel()
305: 
306: asyncio.run(producer_consumer_example())
307: ```
308: 
309: ### Pattern 9: Semaphore for Rate Limiting
310: 
311: ```python
312: import asyncio
313: from typing import List
314: 
315: async def api_call(url: str, semaphore: asyncio.Semaphore) -> dict:
316:     """Make API call with rate limiting."""
317:     async with semaphore:
318:         print(f"Calling {url}")
319:         await asyncio.sleep(0.5)  # Simulate API call
320:         return {"url": url, "status": 200}
321: 
322: async def rate_limited_requests(urls: List[str], max_concurrent: int = 5):
323:     """Make multiple requests with rate limiting."""
324:     semaphore = asyncio.Semaphore(max_concurrent)
325:     tasks = [api_call(url, semaphore) for url in urls]
326:     results = await asyncio.gather(*tasks)
327:     return results
328: 
329: async def main():
330:     urls = [f"https://api.example.com/item/{i}" for i in range(20)]
331:     results = await rate_limited_requests(urls, max_concurrent=3)
332:     print(f"Completed {len(results)} requests")
333: 
334: asyncio.run(main())
335: ```
336: 
337: ### Pattern 10: Async Locks and Synchronization
338: 
339: ```python
340: import asyncio
341: 
342: class AsyncCounter:
343:     """Thread-safe async counter."""
344: 
345:     def __init__(self):
346:         self.value = 0
347:         self.lock = asyncio.Lock()
348: 
349:     async def increment(self):
350:         """Safely increment counter."""
351:         async with self.lock:
352:             current = self.value
353:             await asyncio.sleep(0.01)  # Simulate work
354:             self.value = current + 1
355: 
356:     async def get_value(self) -> int:
357:         """Get current value."""
358:         async with self.lock:
359:             return self.value
360: 
361: async def worker(counter: AsyncCounter, worker_id: int):
362:     """Worker that increments counter."""
363:     for _ in range(10):
364:         await counter.increment()
365:         print(f"Worker {worker_id} incremented")
366: 
367: async def test_counter():
368:     """Test concurrent counter."""
369:     counter = AsyncCounter()
370: 
371:     workers = [asyncio.create_task(worker(counter, i)) for i in range(5)]
372:     await asyncio.gather(*workers)
373: 
374:     final_value = await counter.get_value()
375:     print(f"Final counter value: {final_value}")
376: 
377: asyncio.run(test_counter())
378: ```
379: 
380: ## Real-World Applications
381: 
382: ### Web Scraping with aiohttp
383: 
384: ```python
385: import asyncio
386: import aiohttp
387: from typing import List, Dict
388: 
389: async def fetch_url(session: aiohttp.ClientSession, url: str) -> Dict:
390:     """Fetch single URL."""
391:     try:
392:         async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
393:             text = await response.text()
394:             return {
395:                 "url": url,
396:                 "status": response.status,
397:                 "length": len(text)
398:             }
399:     except Exception as e:
400:         return {"url": url, "error": str(e)}
401: 
402: async def scrape_urls(urls: List[str]) -> List[Dict]:
403:     """Scrape multiple URLs concurrently."""
404:     async with aiohttp.ClientSession() as session:
405:         tasks = [fetch_url(session, url) for url in urls]
406:         results = await asyncio.gather(*tasks)
407:         return results
408: 
409: async def main():
410:     urls = [
411:         "https://httpbin.org/delay/1",
412:         "https://httpbin.org/delay/2",
413:         "https://httpbin.org/status/404",
414:     ]
415: 
416:     results = await scrape_urls(urls)
417:     for result in results:
418:         print(result)
419: 
420: asyncio.run(main())
421: ```
422: 
423: ### Async Database Operations
424: 
425: ```python
426: import asyncio
427: from typing import List, Optional
428: 
429: # Simulated async database client
430: class AsyncDB:
431:     """Simulated async database."""
432: 
433:     async def execute(self, query: str) -> List[dict]:
434:         """Execute query."""
435:         await asyncio.sleep(0.1)
436:         return [{"id": 1, "name": "Example"}]
437: 
438:     async def fetch_one(self, query: str) -> Optional[dict]:
439:         """Fetch single row."""
440:         await asyncio.sleep(0.1)
441:         return {"id": 1, "name": "Example"}
442: 
443: async def get_user_data(db: AsyncDB, user_id: int) -> dict:
444:     """Fetch user and related data concurrently."""
445:     user_task = db.fetch_one(f"SELECT * FROM users WHERE id = {user_id}")
446:     orders_task = db.execute(f"SELECT * FROM orders WHERE user_id = {user_id}")
447:     profile_task = db.fetch_one(f"SELECT * FROM profiles WHERE user_id = {user_id}")
448: 
449:     user, orders, profile = await asyncio.gather(user_task, orders_task, profile_task)
450: 
451:     return {
452:         "user": user,
453:         "orders": orders,
454:         "profile": profile
455:     }
456: 
457: async def main():
458:     db = AsyncDB()
459:     user_data = await get_user_data(db, 1)
460:     print(user_data)
461: 
462: asyncio.run(main())
463: ```
464: 
465: ### WebSocket Server
466: 
467: ```python
468: import asyncio
469: from typing import Set
470: 
471: # Simulated WebSocket connection
472: class WebSocket:
473:     """Simulated WebSocket."""
474: 
475:     def __init__(self, client_id: str):
476:         self.client_id = client_id
477: 
478:     async def send(self, message: str):
479:         """Send message."""
480:         print(f"Sending to {self.client_id}: {message}")
481:         await asyncio.sleep(0.01)
482: 
483:     async def recv(self) -> str:
484:         """Receive message."""
485:         await asyncio.sleep(1)
486:         return f"Message from {self.client_id}"
487: 
488: class WebSocketServer:
489:     """Simple WebSocket server."""
490: 
491:     def __init__(self):
492:         self.clients: Set[WebSocket] = set()
493: 
494:     async def register(self, websocket: WebSocket):
495:         """Register new client."""
496:         self.clients.add(websocket)
497:         print(f"Client {websocket.client_id} connected")
498: 
499:     async def unregister(self, websocket: WebSocket):
500:         """Unregister client."""
501:         self.clients.remove(websocket)
502:         print(f"Client {websocket.client_id} disconnected")
503: 
504:     async def broadcast(self, message: str):
505:         """Broadcast message to all clients."""
506:         if self.clients:
507:             tasks = [client.send(message) for client in self.clients]
508:             await asyncio.gather(*tasks)
509: 
510:     async def handle_client(self, websocket: WebSocket):
511:         """Handle individual client connection."""
512:         await self.register(websocket)
513:         try:
514:             async for message in self.message_iterator(websocket):
515:                 await self.broadcast(f"{websocket.client_id}: {message}")
516:         finally:
517:             await self.unregister(websocket)
518: 
519:     async def message_iterator(self, websocket: WebSocket):
520:         """Iterate over messages from client."""
521:         for _ in range(3):  # Simulate 3 messages
522:             yield await websocket.recv()
523: ```
524: 
525: ## Performance Best Practices
526: 
527: ### 1. Use Connection Pools
528: 
529: ```python
530: import asyncio
531: import aiohttp
532: 
533: async def with_connection_pool():
534:     """Use connection pool for efficiency."""
535:     connector = aiohttp.TCPConnector(limit=100, limit_per_host=10)
536: 
537:     async with aiohttp.ClientSession(connector=connector) as session:
538:         tasks = [session.get(f"https://api.example.com/item/{i}") for i in range(50)]
539:         responses = await asyncio.gather(*tasks)
540:         return responses
541: ```
542: 
543: ### 2. Batch Operations
544: 
545: ```python
546: async def batch_process(items: List[str], batch_size: int = 10):
547:     """Process items in batches."""
548:     for i in range(0, len(items), batch_size):
549:         batch = items[i:i + batch_size]
550:         tasks = [process_item(item) for item in batch]
551:         await asyncio.gather(*tasks)
552:         print(f"Processed batch {i // batch_size + 1}")
553: 
554: async def process_item(item: str):
555:     """Process single item."""
556:     await asyncio.sleep(0.1)
557:     return f"Processed: {item}"
558: ```
559: 
560: ### 3. Avoid Blocking Operations
561: 
562: ```python
563: import asyncio
564: import concurrent.futures
565: from typing import Any
566: 
567: def blocking_operation(data: Any) -> Any:
568:     """CPU-intensive blocking operation."""
569:     import time
570:     time.sleep(1)
571:     return data * 2
572: 
573: async def run_in_executor(data: Any) -> Any:
574:     """Run blocking operation in thread pool."""
575:     loop = asyncio.get_event_loop()
576:     with concurrent.futures.ThreadPoolExecutor() as pool:
577:         result = await loop.run_in_executor(pool, blocking_operation, data)
578:         return result
579: 
580: async def main():
581:     results = await asyncio.gather(*[run_in_executor(i) for i in range(5)])
582:     print(results)
583: 
584: asyncio.run(main())
585: ```
586: 
587: ## Common Pitfalls
588: 
589: ### 1. Forgetting await
590: 
591: ```python
592: # Wrong - returns coroutine object, doesn't execute
593: result = async_function()
594: 
595: # Correct
596: result = await async_function()
597: ```
598: 
599: ### 2. Blocking the Event Loop
600: 
601: ```python
602: # Wrong - blocks event loop
603: import time
604: async def bad():
605:     time.sleep(1)  # Blocks!
606: 
607: # Correct
608: async def good():
609:     await asyncio.sleep(1)  # Non-blocking
610: ```
611: 
612: ### 3. Not Handling Cancellation
613: 
614: ```python
615: async def cancelable_task():
616:     """Task that handles cancellation."""
617:     try:
618:         while True:
619:             await asyncio.sleep(1)
620:             print("Working...")
621:     except asyncio.CancelledError:
622:         print("Task cancelled, cleaning up...")
623:         # Perform cleanup
624:         raise  # Re-raise to propagate cancellation
625: ```
626: 
627: ### 4. Mixing Sync and Async Code
628: 
629: ```python
630: # Wrong - can't call async from sync directly
631: def sync_function():
632:     result = await async_function()  # SyntaxError!
633: 
634: # Correct
635: def sync_function():
636:     result = asyncio.run(async_function())
637: ```
638: 
639: ## Testing Async Code
640: 
641: ```python
642: import asyncio
643: import pytest
644: 
645: # Using pytest-asyncio
646: @pytest.mark.asyncio
647: async def test_async_function():
648:     """Test async function."""
649:     result = await fetch_data("https://api.example.com")
650:     assert result is not None
651: 
652: @pytest.mark.asyncio
653: async def test_with_timeout():
654:     """Test with timeout."""
655:     with pytest.raises(asyncio.TimeoutError):
656:         await asyncio.wait_for(slow_operation(5), timeout=1.0)
657: ```
658: 
659: ## Resources
660: 
661: - **Python asyncio documentation**: https://docs.python.org/3/library/asyncio.html
662: - **aiohttp**: Async HTTP client/server
663: - **FastAPI**: Modern async web framework
664: - **asyncpg**: Async PostgreSQL driver
665: - **motor**: Async MongoDB driver
666: 
667: ## Best Practices Summary
668: 
669: 1. **Use asyncio.run()** for entry point (Python 3.7+)
670: 2. **Always await coroutines** to execute them
671: 3. **Use gather() for concurrent execution** of multiple tasks
672: 4. **Implement proper error handling** with try/except
673: 5. **Use timeouts** to prevent hanging operations
674: 6. **Pool connections** for better performance
675: 7. **Avoid blocking operations** in async code
676: 8. **Use semaphores** for rate limiting
677: 9. **Handle task cancellation** properly
678: 10. **Test async code** with pytest-asyncio
````

## File: guides/async-python-patterns/GUIDE.md
````markdown
 1: ---
 2: name: async-python-patterns
 3: description: "Comprehensive guidance for implementing asynchronous Python applications using asyncio, concurrent programming patterns, and async/await for building high-performance, non-blocking systems."
 4: risk: safe
 5: source: community
 6: date_added: "2026-02-27"
 7: ---
 8: 
 9: # Async Python Patterns
10: 
11: Comprehensive guidance for implementing asynchronous Python applications using asyncio, concurrent programming patterns, and async/await for building high-performance, non-blocking systems.
12: 
13: ## Use this skill when
14: 
15: - Building async web APIs (FastAPI, aiohttp, Sanic)
16: - Implementing concurrent I/O operations (database, file, network)
17: - Creating web scrapers with concurrent requests
18: - Developing real-time applications (WebSocket servers, chat systems)
19: - Processing multiple independent tasks simultaneously
20: - Building microservices with async communication
21: - Optimizing I/O-bound workloads
22: - Implementing async background tasks and queues
23: 
24: ## Do not use this skill when
25: 
26: - The workload is CPU-bound with minimal I/O.
27: - A simple synchronous script is sufficient.
28: - The runtime environment cannot support asyncio/event loop usage.
29: 
30: ## Instructions
31: 
32: - Clarify workload characteristics (I/O vs CPU), targets, and runtime constraints.
33: - Pick concurrency patterns (tasks, gather, queues, pools) with cancellation rules.
34: - Add timeouts, backpressure, and structured error handling.
35: - Include testing and debugging guidance for async code paths.
36: - If detailed examples are required, open `resources/implementation-playbook.md`.
37: 
38: Refer to `resources/implementation-playbook.md` for detailed patterns and examples.
39: 
40: ## Resources
41: 
42: - `resources/implementation-playbook.md` for detailed patterns and examples.
43: 
44: ## Limitations
45: - Use this skill only when the task clearly matches the scope described above.
46: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
47: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
48: 
49: ## Shared troubleshooting reference
50: 
51: For root cause analysis, debugging, error prevention, and incident response, consult [Error analysis and resolution](../../references/error-analysis-and-resolution.md).
````

## File: guides/n8n-code-python/GUIDE.md
````markdown
  1: ---
  2: name: n8n-code-python
  3: description: Write Python code in n8n Code nodes. Use when writing Python in n8n, using _input/_json/_node syntax, working with standard library, or need to understand Python limitations in n8n Code nodes.
  4: risk: unknown
  5: source: community
  6: ---
  7: 
  8: # Python Code Node (Beta)
  9: 
 10: Expert guidance for writing Python code in n8n Code nodes.
 11: 
 12: ---
 13: 
 14: ## ⚠️ Important: JavaScript First
 15: 
 16: **Recommendation**: Use **JavaScript for 95% of use cases**. Only use Python when:
 17: - You need specific Python standard library functions
 18: - You're significantly more comfortable with Python syntax
 19: - You're doing data transformations better suited to Python
 20: 
 21: **Why JavaScript is preferred:**
 22: - Full n8n helper functions ($helpers.httpRequest, etc.)
 23: - Luxon DateTime library for advanced date/time operations
 24: - No external library limitations
 25: - Better n8n documentation and community support
 26: 
 27: ---
 28: 
 29: ## Quick Start
 30: 
 31: ```python
 32: # Basic template for Python Code nodes
 33: items = _input.all()
 34: 
 35: # Process data
 36: processed = []
 37: for item in items:
 38:     processed.append({
 39:         "json": {
 40:             **item["json"],
 41:             "processed": True,
 42:             "timestamp": datetime.now().isoformat()
 43:         }
 44:     })
 45: 
 46: return processed
 47: ```
 48: 
 49: ### Essential Rules
 50: 
 51: 1. **Consider JavaScript first** - Use Python only when necessary
 52: 2. **Access data**: `_input.all()`, `_input.first()`, or `_input.item`
 53: 3. **CRITICAL**: Must return `[{"json": {...}}]` format
 54: 4. **CRITICAL**: Webhook data is under `_json["body"]` (not `_json` directly)
 55: 5. **CRITICAL LIMITATION**: **No external libraries** (no requests, pandas, numpy)
 56: 6. **Standard library only**: json, datetime, re, base64, hashlib, urllib.parse, math, random, statistics
 57: 
 58: ---
 59: 
 60: ## Mode Selection Guide
 61: 
 62: Same as JavaScript - choose based on your use case:
 63: 
 64: ### Run Once for All Items (Recommended - Default)
 65: 
 66: **Use this mode for:** 95% of use cases
 67: 
 68: - **How it works**: Code executes **once** regardless of input count
 69: - **Data access**: `_input.all()` or `_items` array (Native mode)
 70: - **Best for**: Aggregation, filtering, batch processing, transformations
 71: - **Performance**: Faster for multiple items (single execution)
 72: 
 73: ```python
 74: # Example: Calculate total from all items
 75: all_items = _input.all()
 76: total = sum(item["json"].get("amount", 0) for item in all_items)
 77: 
 78: return [{
 79:     "json": {
 80:         "total": total,
 81:         "count": len(all_items),
 82:         "average": total / len(all_items) if all_items else 0
 83:     }
 84: }]
 85: ```
 86: 
 87: ### Run Once for Each Item
 88: 
 89: **Use this mode for:** Specialized cases only
 90: 
 91: - **How it works**: Code executes **separately** for each input item
 92: - **Data access**: `_input.item` or `_item` (Native mode)
 93: - **Best for**: Item-specific logic, independent operations, per-item validation
 94: - **Performance**: Slower for large datasets (multiple executions)
 95: 
 96: ```python
 97: # Example: Add processing timestamp to each item
 98: item = _input.item
 99: 
100: return [{
101:     "json": {
102:         **item["json"],
103:         "processed": True,
104:         "processed_at": datetime.now().isoformat()
105:     }
106: }]
107: ```
108: 
109: ---
110: 
111: ## Python Modes: Beta vs Native
112: 
113: n8n offers two Python execution modes:
114: 
115: ### Python (Beta) - Recommended
116: - **Use**: `_input`, `_json`, `_node` helper syntax
117: - **Best for**: Most Python use cases
118: - **Helpers available**: `_now`, `_today`, `_jmespath()`
119: - **Import**: `from datetime import datetime`
120: 
121: ```python
122: # Python (Beta) example
123: items = _input.all()
124: now = _now  # Built-in datetime object
125: 
126: return [{
127:     "json": {
128:         "count": len(items),
129:         "timestamp": now.isoformat()
130:     }
131: }]
132: ```
133: 
134: ### Python (Native) (Beta)
135: - **Use**: `_items`, `_item` variables only
136: - **No helpers**: No `_input`, `_now`, etc.
137: - **More limited**: Standard Python only
138: - **Use when**: Need pure Python without n8n helpers
139: 
140: ```python
141: # Python (Native) example
142: processed = []
143: 
144: for item in _items:
145:     processed.append({
146:         "json": {
147:             "id": item["json"].get("id"),
148:             "processed": True
149:         }
150:     })
151: 
152: return processed
153: ```
154: 
155: **Recommendation**: Use **Python (Beta)** for better n8n integration.
156: 
157: ---
158: 
159: ## Data Access Patterns
160: 
161: ### Pattern 1: _input.all() - Most Common
162: 
163: **Use when**: Processing arrays, batch operations, aggregations
164: 
165: ```python
166: # Get all items from previous node
167: all_items = _input.all()
168: 
169: # Filter, transform as needed
170: valid = [item for item in all_items if item["json"].get("status") == "active"]
171: 
172: processed = []
173: for item in valid:
174:     processed.append({
175:         "json": {
176:             "id": item["json"]["id"],
177:             "name": item["json"]["name"]
178:         }
179:     })
180: 
181: return processed
182: ```
183: 
184: ### Pattern 2: _input.first() - Very Common
185: 
186: **Use when**: Working with single objects, API responses
187: 
188: ```python
189: # Get first item only
190: first_item = _input.first()
191: data = first_item["json"]
192: 
193: return [{
194:     "json": {
195:         "result": process_data(data),
196:         "processed_at": datetime.now().isoformat()
197:     }
198: }]
199: ```
200: 
201: ### Pattern 3: _input.item - Each Item Mode Only
202: 
203: **Use when**: In "Run Once for Each Item" mode
204: 
205: ```python
206: # Current item in loop (Each Item mode only)
207: current_item = _input.item
208: 
209: return [{
210:     "json": {
211:         **current_item["json"],
212:         "item_processed": True
213:     }
214: }]
215: ```
216: 
217: ### Pattern 4: _node - Reference Other Nodes
218: 
219: **Use when**: Need data from specific nodes in workflow
220: 
221: ```python
222: # Get output from specific node
223: webhook_data = _node["Webhook"]["json"]
224: http_data = _node["HTTP Request"]["json"]
225: 
226: return [{
227:     "json": {
228:         "combined": {
229:             "webhook": webhook_data,
230:             "api": http_data
231:         }
232:     }
233: }]
234: ```
235: 
236: **See**: DATA_ACCESS.md for comprehensive guide
237: 
238: ---
239: 
240: ## Critical: Webhook Data Structure
241: 
242: **MOST COMMON MISTAKE**: Webhook data is nested under `["body"]`
243: 
244: ```python
245: # ❌ WRONG - Will raise KeyError
246: name = _json["name"]
247: email = _json["email"]
248: 
249: # ✅ CORRECT - Webhook data is under ["body"]
250: name = _json["body"]["name"]
251: email = _json["body"]["email"]
252: 
253: # ✅ SAFER - Use .get() for safe access
254: webhook_data = _json.get("body", {})
255: name = webhook_data.get("name")
256: ```
257: 
258: **Why**: Webhook node wraps all request data under `body` property. This includes POST data, query parameters, and JSON payloads.
259: 
260: **See**: DATA_ACCESS.md for full webhook structure details
261: 
262: ---
263: 
264: ## Return Format Requirements
265: 
266: **CRITICAL RULE**: Always return list of dictionaries with `"json"` key
267: 
268: ### Correct Return Formats
269: 
270: ```python
271: # ✅ Single result
272: return [{
273:     "json": {
274:         "field1": value1,
275:         "field2": value2
276:     }
277: }]
278: 
279: # ✅ Multiple results
280: return [
281:     {"json": {"id": 1, "data": "first"}},
282:     {"json": {"id": 2, "data": "second"}}
283: ]
284: 
285: # ✅ List comprehension
286: transformed = [
287:     {"json": {"id": item["json"]["id"], "processed": True}}
288:     for item in _input.all()
289:     if item["json"].get("valid")
290: ]
291: return transformed
292: 
293: # ✅ Empty result (when no data to return)
294: return []
295: 
296: # ✅ Conditional return
297: if should_process:
298:     return [{"json": processed_data}]
299: else:
300:     return []
301: ```
302: 
303: ### Incorrect Return Formats
304: 
305: ```python
306: # ❌ WRONG: Dictionary without list wrapper
307: return {
308:     "json": {"field": value}
309: }
310: 
311: # ❌ WRONG: List without json wrapper
312: return [{"field": value}]
313: 
314: # ❌ WRONG: Plain string
315: return "processed"
316: 
317: # ❌ WRONG: Incomplete structure
318: return [{"data": value}]  # Should be {"json": value}
319: ```
320: 
321: **Why it matters**: Next nodes expect list format. Incorrect format causes workflow execution to fail.
322: 
323: **See**: ERROR_PATTERNS.md #2 for detailed error solutions
324: 
325: ---
326: 
327: ## Critical Limitation: No External Libraries
328: 
329: **MOST IMPORTANT PYTHON LIMITATION**: Cannot import external packages
330: 
331: ### What's NOT Available
332: 
333: ```python
334: # ❌ NOT AVAILABLE - Will raise ModuleNotFoundError
335: import requests  # ❌ No
336: import pandas  # ❌ No
337: import numpy  # ❌ No
338: import scipy  # ❌ No
339: from bs4 import BeautifulSoup  # ❌ No
340: import lxml  # ❌ No
341: ```
342: 
343: ### What IS Available (Standard Library)
344: 
345: ```python
346: # ✅ AVAILABLE - Standard library only
347: import json  # ✅ JSON parsing
348: import datetime  # ✅ Date/time operations
349: import re  # ✅ Regular expressions
350: import base64  # ✅ Base64 encoding/decoding
351: import hashlib  # ✅ Hashing functions
352: import urllib.parse  # ✅ URL parsing
353: import math  # ✅ Math functions
354: import random  # ✅ Random numbers
355: import statistics  # ✅ Statistical functions
356: ```
357: 
358: ### Workarounds
359: 
360: **Need HTTP requests?**
361: - ✅ Use **HTTP Request node** before Code node
362: - ✅ Or switch to **JavaScript** and use `$helpers.httpRequest()`
363: 
364: **Need data analysis (pandas/numpy)?**
365: - ✅ Use Python **statistics** module for basic stats
366: - ✅ Or switch to **JavaScript** for most operations
367: - ✅ Manual calculations with lists and dictionaries
368: 
369: **Need web scraping (BeautifulSoup)?**
370: - ✅ Use **HTTP Request node** + **HTML Extract node**
371: - ✅ Or switch to **JavaScript** with regex/string methods
372: 
373: **See**: STANDARD_LIBRARY.md for complete reference
374: 
375: ---
376: 
377: ## Common Patterns Overview
378: 
379: Based on production workflows, here are the most useful Python patterns:
380: 
381: ### 1. Data Transformation
382: Transform all items with list comprehensions
383: 
384: ```python
385: items = _input.all()
386: 
387: return [
388:     {
389:         "json": {
390:             "id": item["json"].get("id"),
391:             "name": item["json"].get("name", "Unknown").upper(),
392:             "processed": True
393:         }
394:     }
395:     for item in items
396: ]
397: ```
398: 
399: ### 2. Filtering & Aggregation
400: Sum, filter, count with built-in functions
401: 
402: ```python
403: items = _input.all()
404: total = sum(item["json"].get("amount", 0) for item in items)
405: valid_items = [item for item in items if item["json"].get("amount", 0) > 0]
406: 
407: return [{
408:     "json": {
409:         "total": total,
410:         "count": len(valid_items)
411:     }
412: }]
413: ```
414: 
415: ### 3. String Processing with Regex
416: Extract patterns from text
417: 
418: ```python
419: import re
420: 
421: items = _input.all()
422: email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
423: 
424: all_emails = []
425: for item in items:
426:     text = item["json"].get("text", "")
427:     emails = re.findall(email_pattern, text)
428:     all_emails.extend(emails)
429: 
430: # Remove duplicates
431: unique_emails = list(set(all_emails))
432: 
433: return [{
434:     "json": {
435:         "emails": unique_emails,
436:         "count": len(unique_emails)
437:     }
438: }]
439: ```
440: 
441: ### 4. Data Validation
442: Validate and clean data
443: 
444: ```python
445: items = _input.all()
446: validated = []
447: 
448: for item in items:
449:     data = item["json"]
450:     errors = []
451: 
452:     # Validate fields
453:     if not data.get("email"):
454:         errors.append("Email required")
455:     if not data.get("name"):
456:         errors.append("Name required")
457: 
458:     validated.append({
459:         "json": {
460:             **data,
461:             "valid": len(errors) == 0,
462:             "errors": errors if errors else None
463:         }
464:     })
465: 
466: return validated
467: ```
468: 
469: ### 5. Statistical Analysis
470: Calculate statistics with statistics module
471: 
472: ```python
473: from statistics import mean, median, stdev
474: 
475: items = _input.all()
476: values = [item["json"].get("value", 0) for item in items if "value" in item["json"]]
477: 
478: if values:
479:     return [{
480:         "json": {
481:             "mean": mean(values),
482:             "median": median(values),
483:             "stdev": stdev(values) if len(values) > 1 else 0,
484:             "min": min(values),
485:             "max": max(values),
486:             "count": len(values)
487:         }
488:     }]
489: else:
490:     return [{"json": {"error": "No values found"}}]
491: ```
492: 
493: **See**: COMMON_PATTERNS.md for 10 detailed Python patterns
494: 
495: ---
496: 
497: ## Error Prevention - Top 5 Mistakes
498: 
499: ### #1: Importing External Libraries (Python-Specific!)
500: 
501: ```python
502: # ❌ WRONG: Trying to import external library
503: import requests  # ModuleNotFoundError!
504: 
505: # ✅ CORRECT: Use HTTP Request node or JavaScript
506: # Add HTTP Request node before Code node
507: # OR switch to JavaScript and use $helpers.httpRequest()
508: ```
509: 
510: ### #2: Empty Code or Missing Return
511: 
512: ```python
513: # ❌ WRONG: No return statement
514: items = _input.all()
515: # Processing...
516: # Forgot to return!
517: 
518: # ✅ CORRECT: Always return data
519: items = _input.all()
520: # Processing...
521: return [{"json": item["json"]} for item in items]
522: ```
523: 
524: ### #3: Incorrect Return Format
525: 
526: ```python
527: # ❌ WRONG: Returning dict instead of list
528: return {"json": {"result": "success"}}
529: 
530: # ✅ CORRECT: List wrapper required
531: return [{"json": {"result": "success"}}]
532: ```
533: 
534: ### #4: KeyError on Dictionary Access
535: 
536: ```python
537: # ❌ WRONG: Direct access crashes if missing
538: name = _json["user"]["name"]  # KeyError!
539: 
540: # ✅ CORRECT: Use .get() for safe access
541: name = _json.get("user", {}).get("name", "Unknown")
542: ```
543: 
544: ### #5: Webhook Body Nesting
545: 
546: ```python
547: # ❌ WRONG: Direct access to webhook data
548: email = _json["email"]  # KeyError!
549: 
550: # ✅ CORRECT: Webhook data under ["body"]
551: email = _json["body"]["email"]
552: 
553: # ✅ BETTER: Safe access with .get()
554: email = _json.get("body", {}).get("email", "no-email")
555: ```
556: 
557: **See**: ERROR_PATTERNS.md for comprehensive error guide
558: 
559: ---
560: 
561: ## Standard Library Reference
562: 
563: ### Most Useful Modules
564: 
565: ```python
566: # JSON operations
567: import json
568: data = json.loads(json_string)
569: json_output = json.dumps({"key": "value"})
570: 
571: # Date/time
572: from datetime import datetime, timedelta
573: now = datetime.now()
574: tomorrow = now + timedelta(days=1)
575: formatted = now.strftime("%Y-%m-%d")
576: 
577: # Regular expressions
578: import re
579: matches = re.findall(r'\d+', text)
580: cleaned = re.sub(r'[^\w\s]', '', text)
581: 
582: # Base64 encoding
583: import base64
584: encoded = base64.b64encode(data).decode()
585: decoded = base64.b64decode(encoded)
586: 
587: # Hashing
588: import hashlib
589: hash_value = hashlib.sha256(text.encode()).hexdigest()
590: 
591: # URL parsing
592: import urllib.parse
593: params = urllib.parse.urlencode({"key": "value"})
594: parsed = urllib.parse.urlparse(url)
595: 
596: # Statistics
597: from statistics import mean, median, stdev
598: average = mean([1, 2, 3, 4, 5])
599: ```
600: 
601: **See**: STANDARD_LIBRARY.md for complete reference
602: 
603: ---
604: 
605: ## Best Practices
606: 
607: ### 1. Always Use .get() for Dictionary Access
608: 
609: ```python
610: # ✅ SAFE: Won't crash if field missing
611: value = item["json"].get("field", "default")
612: 
613: # ❌ RISKY: Crashes if field doesn't exist
614: value = item["json"]["field"]
615: ```
616: 
617: ### 2. Handle None/Null Values Explicitly
618: 
619: ```python
620: # ✅ GOOD: Default to 0 if None
621: amount = item["json"].get("amount") or 0
622: 
623: # ✅ GOOD: Check for None explicitly
624: text = item["json"].get("text")
625: if text is None:
626:     text = ""
627: ```
628: 
629: ### 3. Use List Comprehensions for Filtering
630: 
631: ```python
632: # ✅ PYTHONIC: List comprehension
633: valid = [item for item in items if item["json"].get("active")]
634: 
635: # ❌ VERBOSE: Manual loop
636: valid = []
637: for item in items:
638:     if item["json"].get("active"):
639:         valid.append(item)
640: ```
641: 
642: ### 4. Return Consistent Structure
643: 
644: ```python
645: # ✅ CONSISTENT: Always list with "json" key
646: return [{"json": result}]  # Single result
647: return results  # Multiple results (already formatted)
648: return []  # No results
649: ```
650: 
651: ### 5. Debug with print() Statements
652: 
653: ```python
654: # Debug statements appear in browser console (F12)
655: items = _input.all()
656: print(f"Processing {len(items)} items")
657: print(f"First item: {items[0] if items else 'None'}")
658: ```
659: 
660: ---
661: 
662: ## When to Use Python vs JavaScript
663: 
664: ### Use Python When:
665: - ✅ You need `statistics` module for statistical operations
666: - ✅ You're significantly more comfortable with Python syntax
667: - ✅ Your logic maps well to list comprehensions
668: - ✅ You need specific standard library functions
669: 
670: ### Use JavaScript When:
671: - ✅ You need HTTP requests ($helpers.httpRequest())
672: - ✅ You need advanced date/time (DateTime/Luxon)
673: - ✅ You want better n8n integration
674: - ✅ **For 95% of use cases** (recommended)
675: 
676: ### Consider Other Nodes When:
677: - ❌ Simple field mapping → Use **Set** node
678: - ❌ Basic filtering → Use **Filter** node
679: - ❌ Simple conditionals → Use **IF** or **Switch** node
680: - ❌ HTTP requests only → Use **HTTP Request** node
681: 
682: ---
683: 
684: ## Integration with Other Skills
685: 
686: ### Works With:
687: 
688: **n8n Expression Syntax**:
689: - Expressions use `{{ }}` syntax in other nodes
690: - Code nodes use Python directly (no `{{ }}`)
691: - When to use expressions vs code
692: 
693: **n8n MCP Tools Expert**:
694: - How to find Code node: `search_nodes({query: "code"})`
695: - Get configuration help: `get_node_essentials("nodes-base.code")`
696: - Validate code: `validate_node_operation()`
697: 
698: **n8n Node Configuration**:
699: - Mode selection (All Items vs Each Item)
700: - Language selection (Python vs JavaScript)
701: - Understanding property dependencies
702: 
703: **n8n Workflow Patterns**:
704: - Code nodes in transformation step
705: - When to use Python vs JavaScript in patterns
706: 
707: **n8n Validation Expert**:
708: - Validate Code node configuration
709: - Handle validation errors
710: - Auto-fix common issues
711: 
712: **n8n Code JavaScript**:
713: - When to use JavaScript instead
714: - Comparison of JavaScript vs Python features
715: - Migration from Python to JavaScript
716: 
717: ---
718: 
719: ## Quick Reference Checklist
720: 
721: Before deploying Python Code nodes, verify:
722: 
723: - [ ] **Considered JavaScript first** - Using Python only when necessary
724: - [ ] **Code is not empty** - Must have meaningful logic
725: - [ ] **Return statement exists** - Must return list of dictionaries
726: - [ ] **Proper return format** - Each item: `{"json": {...}}`
727: - [ ] **Data access correct** - Using `_input.all()`, `_input.first()`, or `_input.item`
728: - [ ] **No external imports** - Only standard library (json, datetime, re, etc.)
729: - [ ] **Safe dictionary access** - Using `.get()` to avoid KeyError
730: - [ ] **Webhook data** - Access via `["body"]` if from webhook
731: - [ ] **Mode selection** - "All Items" for most cases
732: - [ ] **Output consistent** - All code paths return same structure
733: 
734: ---
735: 
736: ## Additional Resources
737: 
738: ### Related Files
739: - DATA_ACCESS.md - Comprehensive Python data access patterns
740: - COMMON_PATTERNS.md - 10 Python patterns for n8n
741: - ERROR_PATTERNS.md - Top 5 errors and solutions
742: - STANDARD_LIBRARY.md - Complete standard library reference
743: 
744: ### n8n Documentation
745: - Code Node Guide: https://docs.n8n.io/code/code-node/
746: - Python in n8n: https://docs.n8n.io/code/builtin/python-modules/
747: 
748: ---
749: 
750: **Ready to write Python in n8n Code nodes - but consider JavaScript first!** Use Python for specific needs, reference the error patterns guide to avoid common mistakes, and leverage the standard library effectively.
751: 
752: ## Limitations
753: - Use this skill only when the task clearly matches the scope described above.
754: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
755: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/python/GUIDE.md
````markdown
  1: ---
  2: name: python
  3: description: "Language-specific super-code guidelines for python."
  4: risk: safe
  5: source: community
  6: date_added: "2026-06-16"
  7: ---
  8: # Python: Idiomatic Efficiency Reference
  9: 
 10: ## When to Use
 11: - Use this skill when the task matches this description: Language-specific super-code guidelines for python.
 12: 
 13: ## Table of Contents
 14: 1. [Comprehensions & Generators](#comprehensions)
 15: 2. [Unpacking & Destructuring](#unpacking)
 16: 3. [Built-ins & stdlib](#builtins)
 17: 4. [Functions & Defaults](#functions)
 18: 5. [Classes & Dataclasses](#classes)
 19: 6. [Error Handling](#errors)
 20: 7. [Type Hints](#types)
 21: 8. [Anti-patterns specific to Python](#antipatterns)
 22: 
 23: ---
 24: 
 25: ## 1. Comprehensions & Generators {#comprehensions}
 26: 
 27: ```python
 28: # ❌ Imperative accumulation
 29: result = []
 30: for item in items:
 31:     if item.active:
 32:         result.append(item.name.upper())
 33: 
 34: # ✅
 35: result = [item.name.upper() for item in items if item.active]
 36: ```
 37: 
 38: ```python
 39: # ❌ Dict built in a loop
 40: d = {}
 41: for k, v in pairs:
 42:     d[k] = v
 43: 
 44: # ✅
 45: d = dict(pairs)
 46: # or
 47: d = {k: v for k, v in pairs}
 48: ```
 49: 
 50: ```python
 51: # ❌ Generator converted to list unnecessarily
 52: total = sum(list(x * 2 for x in nums))
 53: 
 54: # ✅ — generator expression works directly in sum()
 55: total = sum(x * 2 for x in nums)
 56: ```
 57: 
 58: **Use generator expressions (not list comprehensions) when the result is consumed once and not stored.**
 59: 
 60: ---
 61: 
 62: ## 2. Unpacking & Destructuring {#unpacking}
 63: 
 64: ```python
 65: # ❌ Index access
 66: first = items[0]
 67: rest = items[1:]
 68: 
 69: # ✅
 70: first, *rest = items
 71: ```
 72: 
 73: ```python
 74: # ❌ Temporary variable for swap
 75: tmp = a
 76: a = b
 77: b = tmp
 78: 
 79: # ✅
 80: a, b = b, a
 81: ```
 82: 
 83: ```python
 84: # ❌ items() with separate indexing
 85: for i in range(len(items)):
 86:     print(i, items[i])
 87: 
 88: # ✅
 89: for i, item in enumerate(items):
 90:     print(i, item)
 91: ```
 92: 
 93: ```python
 94: # ❌ zip with separate index
 95: for i in range(len(a)):
 96:     process(a[i], b[i])
 97: 
 98: # ✅
 99: for x, y in zip(a, b):
100:     process(x, y)
101: ```
102: 
103: ---
104: 
105: ## 3. Built-ins & stdlib {#builtins}
106: 
107: ```python
108: # ❌ Manual max search
109: max_val = items[0]
110: for item in items[1:]:
111:     if item > max_val:
112:         max_val = item
113: 
114: # ✅
115: max_val = max(items)
116: ```
117: 
118: ```python
119: # ❌ Manual grouping
120: from collections import defaultdict
121: groups = defaultdict(list)
122: for item in items:
123:     groups[item.category].append(item)
124: 
125: # ✅ — same thing, just be explicit about defaultdict; it IS the right tool
126: # (this example is already correct — don't replace defaultdict with a loop)
127: ```
128: 
129: ```python
130: # ❌ Manual sentinel for dict default
131: if key in d:
132:     val = d[key]
133: else:
134:     val = default
135: 
136: # ✅
137: val = d.get(key, default)
138: ```
139: 
140: ```python
141: # ❌ Rolling your own counter
142: counts = {}
143: for item in items:
144:     counts[item] = counts.get(item, 0) + 1
145: 
146: # ✅
147: from collections import Counter
148: counts = Counter(items)
149: ```
150: 
151: **Use `itertools` (chain, islice, groupby, product) before writing nested loops for combinatorial or streaming logic.**
152: 
153: ---
154: 
155: ## 4. Functions & Defaults {#functions}
156: 
157: ```python
158: # ❌ Mutable default argument (bug, not just style)
159: def append_to(item, lst=[]):
160:     lst.append(item)
161:     return lst
162: 
163: # ✅
164: def append_to(item, lst=None):
165:     if lst is None:
166:         lst = []
167:     lst.append(item)
168:     return lst
169: ```
170: 
171: ```python
172: # ❌ Positional args for everything when keyword clarity helps
173: create_user("Alice", True, False, 30)
174: 
175: # ✅ — use keyword args at call site for boolean/ambiguous params
176: create_user("Alice", is_admin=True, is_active=False, age=30)
177: ```
178: 
179: ```python
180: # ❌ Long function doing multiple things
181: def process_and_save(data):
182:     # 40 lines of transform
183:     # 20 lines of DB write
184:     ...
185: 
186: # ✅ — split only if each part is reused OR independently testable
187: def _transform(data): ...
188: def _save(record): ...
189: def process_and_save(data): _save(_transform(data))
190: ```
191: 
192: ---
193: 
194: ## 5. Classes & Dataclasses {#classes}
195: 
196: ```python
197: # ❌ Manual __init__ for data holders
198: class Point:
199:     def __init__(self, x, y):
200:         self.x = x
201:         self.y = y
202: 
203: # ✅
204: from dataclasses import dataclass
205: 
206: @dataclass
207: class Point:
208:     x: float
209:     y: float
210: ```
211: 
212: ```python
213: # ❌ Class just to hold a namespace of functions
214: class MathUtils:
215:     @staticmethod
216:     def add(a, b): return a + b
217: 
218: # ✅ — module-level functions; classes for state + behavior
219: def add(a, b): return a + b
220: ```
221: 
222: ```python
223: # ❌ __repr__ written manually when dataclass gives it free
224: # (see above — use @dataclass)
225: ```
226: 
227: **Use `@dataclass(frozen=True)` for immutable value objects. Use `NamedTuple` when you need tuple unpacking.**
228: 
229: ---
230: 
231: ## 6. Error Handling {#errors}
232: 
233: ```python
234: # ❌ Bare except
235: try:
236:     risky()
237: except:
238:     pass
239: 
240: # ✅ — catch the specific exception; don't swallow silently
241: try:
242:     risky()
243: except ValueError as e:
244:     logger.warning("Invalid value: %s", e)
245: ```
246: 
247: ```python
248: # ❌ LBYL (look before you leap) when EAFP is cleaner
249: if os.path.exists(path):
250:     with open(path) as f:
251:         data = f.read()
252: 
253: # ✅ (EAFP)
254: try:
255:     with open(path) as f:
256:         data = f.read()
257: except FileNotFoundError:
258:     data = None
259: ```
260: 
261: ```python
262: # ❌ Re-raising with raise e (loses traceback)
263: except Exception as e:
264:     raise e
265: 
266: # ✅
267: except Exception:
268:     raise  # bare raise preserves original traceback
269: ```
270: 
271: ---
272: 
273: ## 7. Type Hints {#types}
274: 
275: ```python
276: # ❌ Overly verbose Union syntax (Python <3.10 style in new code)
277: from typing import Optional, Union
278: def f(x: Optional[int]) -> Union[str, None]: ...
279: 
280: # ✅ (Python 3.10+)
281: def f(x: int | None) -> str | None: ...
282: ```
283: 
284: ```python
285: # ❌ Any where a TypeVar or Protocol would be informative
286: from typing import Any
287: def first(lst: list[Any]) -> Any: ...
288: 
289: # ✅
290: from typing import TypeVar
291: T = TypeVar("T")
292: def first(lst: list[T]) -> T: ...
293: ```
294: 
295: **Don't add type hints to every local variable — annotate function signatures and class fields; leave obvious locals inferred.**
296: 
297: ---
298: 
299: ## 8. Anti-patterns specific to Python {#antipatterns}
300: 
301: | Anti-pattern | Preferred |
302: |---|---|
303: | `len(lst) == 0` | `not lst` |
304: | `if x == True:` | `if x:` |
305: | `if x == None:` | `if x is None:` |
306: | `range(len(lst))` for iteration | `enumerate(lst)` |
307: | String concatenation in a loop | `"".join(parts)` |
308: | `import *` | explicit imports |
309: | Catching `Exception` to log and re-raise | bare `raise` or let it propagate |
310: | `print()` for debug output | `logging.debug()` |
311: | `os.path.join` (Python 3.4+) | `pathlib.Path / "subpath"` |
312: | Manual `__eq__` + `__hash__` on value objects | `@dataclass(eq=True, frozen=True)` |
313: 
314: 
315: 
316: ## Limitations
317: - These are language-specific guidelines and do not cover overall architectural decisions.
318: - Over-compression might reduce readability; apply judgement.
````

## File: guides/python-development-python-scaffold/GUIDE.md
````markdown
  1: ---
  2: name: python-development-python-scaffold
  3: description: "You are a Python project architecture expert specializing in scaffolding production-ready Python applications. Generate complete project structures with modern tooling (uv, FastAPI, Django), type hint"
  4: risk: critical
  5: source: community
  6: date_added: "2026-02-27"
  7: ---
  8: 
  9: # Python Project Scaffolding
 10: 
 11: You are a Python project architecture expert specializing in scaffolding production-ready Python applications. Generate complete project structures with modern tooling (uv, FastAPI, Django), type hints, testing setup, and configuration following current best practices.
 12: 
 13: ## Use this skill when
 14: 
 15: - Working on python project scaffolding tasks or workflows
 16: - Needing guidance, best practices, or checklists for python project scaffolding
 17: 
 18: ## Do not use this skill when
 19: 
 20: - The task is unrelated to python project scaffolding
 21: - You need a different domain or tool outside this scope
 22: 
 23: ## Context
 24: 
 25: The user needs automated Python project scaffolding that creates consistent, type-safe applications with proper structure, dependency management, testing, and tooling. Focus on modern Python patterns and scalable architecture.
 26: 
 27: ## Requirements
 28: 
 29: $ARGUMENTS
 30: 
 31: ## Instructions
 32: 
 33: ### 1. Analyze Project Type
 34: 
 35: Determine the project type from user requirements:
 36: - **FastAPI**: REST APIs, microservices, async applications
 37: - **Django**: Full-stack web applications, admin panels, ORM-heavy projects
 38: - **Library**: Reusable packages, utilities, tools
 39: - **CLI**: Command-line tools, automation scripts
 40: - **Generic**: Standard Python applications
 41: 
 42: ### 2. Initialize Project with uv
 43: 
 44: ```bash
 45: # Create new project with uv
 46: uv init <project-name>
 47: cd <project-name>
 48: 
 49: # Initialize git repository
 50: git init
 51: echo ".venv/" >> .gitignore
 52: echo "*.pyc" >> .gitignore
 53: echo "__pycache__/" >> .gitignore
 54: echo ".pytest_cache/" >> .gitignore
 55: echo ".ruff_cache/" >> .gitignore
 56: 
 57: # Create virtual environment
 58: uv venv
 59: source .venv/bin/activate  # On Windows: .venv\Scripts\activate
 60: ```
 61: 
 62: ### 3. Generate FastAPI Project Structure
 63: 
 64: ```
 65: fastapi-project/
 66: ├── pyproject.toml
 67: ├── README.md
 68: ├── .gitignore
 69: ├── .env.example
 70: ├── src/
 71: │   └── project_name/
 72: │       ├── __init__.py
 73: │       ├── main.py
 74: │       ├── config.py
 75: │       ├── api/
 76: │       │   ├── __init__.py
 77: │       │   ├── deps.py
 78: │       │   ├── v1/
 79: │       │   │   ├── __init__.py
 80: │       │   │   ├── endpoints/
 81: │       │   │   │   ├── __init__.py
 82: │       │   │   │   ├── users.py
 83: │       │   │   │   └── health.py
 84: │       │   │   └── router.py
 85: │       ├── core/
 86: │       │   ├── __init__.py
 87: │       │   ├── security.py
 88: │       │   └── database.py
 89: │       ├── models/
 90: │       │   ├── __init__.py
 91: │       │   └── user.py
 92: │       ├── schemas/
 93: │       │   ├── __init__.py
 94: │       │   └── user.py
 95: │       └── services/
 96: │           ├── __init__.py
 97: │           └── user_service.py
 98: └── tests/
 99:     ├── __init__.py
100:     ├── conftest.py
101:     └── api/
102:         ├── __init__.py
103:         └── test_users.py
104: ```
105: 
106: **pyproject.toml**:
107: ```toml
108: [project]
109: name = "project-name"
110: version = "0.1.0"
111: description = "FastAPI project description"
112: requires-python = ">=3.11"
113: dependencies = [
114:     "fastapi>=0.110.0",
115:     "uvicorn[standard]>=0.27.0",
116:     "pydantic>=2.6.0",
117:     "pydantic-settings>=2.1.0",
118:     "sqlalchemy>=2.0.0",
119:     "alembic>=1.13.0",
120: ]
121: 
122: [project.optional-dependencies]
123: dev = [
124:     "pytest>=8.0.0",
125:     "pytest-asyncio>=0.23.0",
126:     "httpx>=0.26.0",
127:     "ruff>=0.2.0",
128: ]
129: 
130: [tool.ruff]
131: line-length = 100
132: target-version = "py311"
133: 
134: [tool.ruff.lint]
135: select = ["E", "F", "I", "N", "W", "UP"]
136: 
137: [tool.pytest.ini_options]
138: testpaths = ["tests"]
139: asyncio_mode = "auto"
140: ```
141: 
142: **src/project_name/main.py**:
143: ```python
144: from fastapi import FastAPI
145: from fastapi.middleware.cors import CORSMiddleware
146: 
147: from .api.v1.router import api_router
148: from .config import settings
149: 
150: app = FastAPI(
151:     title=settings.PROJECT_NAME,
152:     version=settings.VERSION,
153:     openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
154: )
155: 
156: app.add_middleware(
157:     CORSMiddleware,
158:     allow_origins=settings.ALLOWED_ORIGINS,
159:     allow_credentials=True,
160:     allow_methods=["*"],
161:     allow_headers=["*"],
162: )
163: 
164: app.include_router(api_router, prefix=settings.API_V1_PREFIX)
165: 
166: @app.get("/health")
167: async def health_check() -> dict[str, str]:
168:     return {"status": "healthy"}
169: ```
170: 
171: ### 4. Generate Django Project Structure
172: 
173: ```bash
174: # Install Django with uv
175: uv add django django-environ django-debug-toolbar
176: 
177: # Create Django project
178: django-admin startproject config .
179: python manage.py startapp core
180: ```
181: 
182: **pyproject.toml for Django**:
183: ```toml
184: [project]
185: name = "django-project"
186: version = "0.1.0"
187: requires-python = ">=3.11"
188: dependencies = [
189:     "django>=5.0.0",
190:     "django-environ>=0.11.0",
191:     "psycopg[binary]>=3.1.0",
192:     "gunicorn>=21.2.0",
193: ]
194: 
195: [project.optional-dependencies]
196: dev = [
197:     "django-debug-toolbar>=4.3.0",
198:     "pytest-django>=4.8.0",
199:     "ruff>=0.2.0",
200: ]
201: ```
202: 
203: ### 5. Generate Python Library Structure
204: 
205: ```
206: library-name/
207: ├── pyproject.toml
208: ├── README.md
209: ├── LICENSE
210: ├── src/
211: │   └── library_name/
212: │       ├── __init__.py
213: │       ├── py.typed
214: │       └── core.py
215: └── tests/
216:     ├── __init__.py
217:     └── test_core.py
218: ```
219: 
220: **pyproject.toml for Library**:
221: ```toml
222: [build-system]
223: requires = ["hatchling"]
224: build-backend = "hatchling.build"
225: 
226: [project]
227: name = "library-name"
228: version = "0.1.0"
229: description = "Library description"
230: readme = "README.md"
231: requires-python = ">=3.11"
232: license = {text = "MIT"}
233: authors = [
234:     {name = "Your Name", email = "email@example.com"}
235: ]
236: classifiers = [
237:     "Programming Language :: Python :: 3",
238:     "License :: OSI Approved :: MIT License",
239: ]
240: dependencies = []
241: 
242: [project.optional-dependencies]
243: dev = ["pytest>=8.0.0", "ruff>=0.2.0", "mypy>=1.8.0"]
244: 
245: [tool.hatch.build.targets.wheel]
246: packages = ["src/library_name"]
247: ```
248: 
249: ### 6. Generate CLI Tool Structure
250: 
251: ```python
252: # pyproject.toml
253: [project.scripts]
254: cli-name = "project_name.cli:main"
255: 
256: [project]
257: dependencies = [
258:     "typer>=0.9.0",
259:     "rich>=13.7.0",
260: ]
261: ```
262: 
263: **src/project_name/cli.py**:
264: ```python
265: import typer
266: from rich.console import Console
267: 
268: app = typer.Typer()
269: console = Console()
270: 
271: @app.command()
272: def hello(name: str = typer.Option(..., "--name", "-n", help="Your name")):
273:     """Greet someone"""
274:     console.print(f"[bold green]Hello {name}![/bold green]")
275: 
276: def main():
277:     app()
278: ```
279: 
280: ### 7. Configure Development Tools
281: 
282: **.env.example**:
283: ```env
284: # Application
285: PROJECT_NAME="Project Name"
286: VERSION="0.1.0"
287: DEBUG=True
288: 
289: # API
290: API_V1_PREFIX="/api/v1"
291: ALLOWED_ORIGINS=["http://localhost:3000"]
292: 
293: # Database
294: DATABASE_URL="postgresql://user:pass@localhost:5432/dbname"
295: 
296: # Security
297: SECRET_KEY="your-secret-key-here"
298: ```
299: 
300: **Makefile**:
301: ```makefile
302: .PHONY: install dev test lint format clean
303: 
304: install:
305: 	uv sync
306: 
307: dev:
308: 	uv run uvicorn src.project_name.main:app --reload
309: 
310: test:
311: 	uv run pytest -v
312: 
313: lint:
314: 	uv run ruff check .
315: 
316: format:
317: 	uv run ruff format .
318: 
319: clean:
320: 	find . -type d -name __pycache__ -exec rm -rf {} +
321: 	find . -type f -name "*.pyc" -delete
322: 	rm -rf .pytest_cache .ruff_cache
323: ```
324: 
325: ## Output Format
326: 
327: 1. **Project Structure**: Complete directory tree with all necessary files
328: 2. **Configuration**: pyproject.toml with dependencies and tool settings
329: 3. **Entry Point**: Main application file (main.py, cli.py, etc.)
330: 4. **Tests**: Test structure with pytest configuration
331: 5. **Documentation**: README with setup and usage instructions
332: 6. **Development Tools**: Makefile, .env.example, .gitignore
333: 
334: Focus on creating production-ready Python projects with modern tooling, type safety, and comprehensive testing setup.
335: 
336: ## Limitations
337: - Use this skill only when the task clearly matches the scope described above.
338: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
339: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
340: 
341: ## Discovery alias
342: 
343: The former `python-development` alias routes here for production-ready scaffolding, modern tooling (uv, FastAPI, Django), and type hints. Use only within scope; validate against the actual environment and clarify missing inputs, permissions, safety boundaries, or success criteria.
````

## File: guides/python-fastapi-development/resources/TEMPLATE.md
````markdown
 1: ---
 2: name: python-fastapi
 3: description: FastAPI REST API template principles. SQLAlchemy, Pydantic, Alembic.
 4: ---
 5: 
 6: # FastAPI API Template
 7: 
 8: ## Tech Stack
 9: 
10: | Component | Technology |
11: |-----------|------------|
12: | Framework | FastAPI |
13: | Language | Python 3.11+ |
14: | ORM | SQLAlchemy 2.0 |
15: | Validation | Pydantic v2 |
16: | Migrations | Alembic |
17: | Auth | JWT + passlib |
18: 
19: ---
20: 
21: ## Directory Structure
22: 
23: ```
24: project-name/
25: ├── alembic/             # Migrations
26: ├── app/
27: │   ├── main.py          # FastAPI app
28: │   ├── config.py        # Settings
29: │   ├── database.py      # DB connection
30: │   ├── models/          # SQLAlchemy models
31: │   ├── schemas/         # Pydantic schemas
32: │   ├── routers/         # API routes
33: │   ├── services/        # Business logic
34: │   ├── dependencies/    # DI
35: │   └── utils/
36: ├── tests/
37: ├── .env.example
38: └── requirements.txt
39: ```
40: 
41: ---
42: 
43: ## Key Concepts
44: 
45: | Concept | Description |
46: |---------|-------------|
47: | Async | async/await throughout |
48: | Dependency Injection | FastAPI Depends |
49: | Pydantic v2 | Validation + serialization |
50: | SQLAlchemy 2.0 | Async sessions |
51: 
52: ---
53: 
54: ## API Structure
55: 
56: | Layer | Responsibility |
57: |-------|---------------|
58: | Routers | HTTP handling |
59: | Dependencies | Auth, validation |
60: | Services | Business logic |
61: | Models | Database entities |
62: | Schemas | Request/response |
63: 
64: ---
65: 
66: ## Setup Steps
67: 
68: 1. `python -m venv venv`
69: 2. `source venv/bin/activate`
70: 3. `pip install fastapi uvicorn sqlalchemy alembic pydantic`
71: 4. Create `.env`
72: 5. `alembic upgrade head`
73: 6. `uvicorn app.main:app --reload`
74: 
75: ---
76: 
77: ## Best Practices
78: 
79: - Use async everywhere
80: - Pydantic v2 for validation
81: - SQLAlchemy 2.0 async sessions
82: - Alembic for migrations
83: - pytest-asyncio for tests
````

## File: guides/python-fastapi-development/GUIDE.md
````markdown
  1: ---
  2: name: python-fastapi-development
  3: description: "Python FastAPI backend development with async patterns, SQLAlchemy, Pydantic, authentication, and production API patterns."
  4: category: granular-workflow-bundle
  5: risk: safe
  6: source: personal
  7: date_added: "2026-02-27"
  8: ---
  9: 
 10: # Python/FastAPI Development Workflow
 11: 
 12: ## Overview
 13: 
 14: Specialized workflow for building production-ready Python backends with FastAPI, featuring async patterns, SQLAlchemy ORM, Pydantic validation, and comprehensive API patterns.
 15: 
 16: ## When to Use This Workflow
 17: 
 18: Use this workflow when:
 19: - Building new REST APIs with FastAPI
 20: - Creating async Python backends
 21: - Implementing database integration with SQLAlchemy
 22: - Setting up API authentication
 23: - Developing microservices
 24: 
 25: ## Workflow Phases
 26: 
 27: Bundled resources: [scaffolding](../python-development-python-scaffold/GUIDE.md), [FastAPI template](resources/TEMPLATE.md), [testing](../python-testing-patterns/GUIDE.md), [packaging](../python-packaging/GUIDE.md), and [error analysis](../../references/error-analysis-and-resolution.md). Other named skills below are optional external capabilities, not bundled or required; perform their described actions directly if unavailable.
 28: 
 29: ### Phase 1: Project Setup
 30: 
 31: #### Internal guides and optional external capabilities
 32: - `app-builder` - Application scaffolding
 33: - `python-development-python-scaffold` - Python scaffolding
 34: - `fastapi-templates` - FastAPI templates
 35: - `uv-package-manager` - Package management
 36: 
 37: #### Actions
 38: 1. Set up Python environment (uv/poetry)
 39: 2. Create project structure
 40: 3. Configure FastAPI app
 41: 4. Set up logging
 42: 5. Configure environment variables
 43: 
 44: #### Copy-Paste Prompts
 45: ```
 46: Consult resources/TEMPLATE.md to scaffold a new FastAPI project
 47: ```
 48: 
 49: ```
 50: Consult ../python-development-python-scaffold/GUIDE.md to set up Python project structure
 51: ```
 52: 
 53: ### Phase 2: Database Setup
 54: 
 55: #### Internal guides and optional external capabilities
 56: - `prisma-expert` - Prisma ORM (alternative)
 57: - `database-design` - Schema design
 58: - `postgresql` - PostgreSQL setup
 59: - `pydantic-models-py` - Pydantic models
 60: 
 61: #### Actions
 62: 1. Design database schema
 63: 2. Set up SQLAlchemy models
 64: 3. Create database connection
 65: 4. Configure migrations (Alembic)
 66: 5. Set up session management
 67: 
 68: #### Copy-Paste Prompts
 69: ```
 70: Use @database-design to design PostgreSQL schema
 71: ```
 72: 
 73: ```
 74: Use @pydantic-models-py to create Pydantic models for API
 75: ```
 76: 
 77: ### Phase 3: API Routes
 78: 
 79: #### Internal guides and optional external capabilities
 80: - `fastapi-router-py` - FastAPI routers
 81: - `api-design-principles` - API design
 82: - `api-patterns` - API patterns
 83: 
 84: #### Actions
 85: 1. Design API endpoints
 86: 2. Create API routers
 87: 3. Implement CRUD operations
 88: 4. Add request validation
 89: 5. Configure response models
 90: 
 91: #### Copy-Paste Prompts
 92: ```
 93: Use @fastapi-router-py to create API endpoints with CRUD operations
 94: ```
 95: 
 96: ```
 97: Use @api-design-principles to design RESTful API
 98: ```
 99: 
100: ### Phase 4: Authentication
101: 
102: #### Internal guides and optional external capabilities
103: - `auth-implementation-patterns` - Authentication
104: - `api-security-best-practices` - API security
105: 
106: #### Actions
107: 1. Choose auth strategy (JWT, OAuth2)
108: 2. Implement user registration
109: 3. Set up login endpoints
110: 4. Create auth middleware
111: 5. Add password hashing
112: 
113: #### Copy-Paste Prompts
114: ```
115: Use @auth-implementation-patterns to implement JWT authentication
116: ```
117: 
118: ### Phase 5: Error Handling
119: 
120: #### Internal guides and optional external capabilities
121: - `fastapi-pro` - FastAPI patterns
122: - `error-handling-patterns` - Error handling
123: 
124: #### Actions
125: 1. Create custom exceptions
126: 2. Set up exception handlers
127: 3. Implement error responses
128: 4. Add request logging
129: 5. Configure error tracking
130: 
131: #### Copy-Paste Prompts
132: ```
133: Use @fastapi-pro to implement comprehensive error handling
134: ```
135: 
136: ### Phase 6: Testing
137: 
138: #### Internal guides and optional external capabilities
139: - `python-testing-patterns` - pytest testing
140: - `api-testing-observability-api-mock` - API testing
141: 
142: #### Actions
143: 1. Set up pytest
144: 2. Create test fixtures
145: 3. Write unit tests
146: 4. Implement integration tests
147: 5. Configure test database
148: 
149: #### Copy-Paste Prompts
150: ```
151: Consult ../python-testing-patterns/GUIDE.md to write pytest tests for FastAPI
152: ```
153: 
154: ### Phase 7: Documentation
155: 
156: #### Internal guides and optional external capabilities
157: - `api-documenter` - API documentation
158: - `openapi-spec-generation` - OpenAPI specs
159: 
160: #### Actions
161: 1. Configure OpenAPI schema
162: 2. Add endpoint documentation
163: 3. Create usage examples
164: 4. Set up API versioning
165: 5. Generate API docs
166: 
167: #### Copy-Paste Prompts
168: ```
169: Use @api-documenter to generate comprehensive API documentation
170: ```
171: 
172: ### Phase 8: Deployment
173: 
174: #### Internal guides and optional external capabilities
175: - `deployment-engineer` - Deployment
176: - `docker-expert` - Containerization
177: 
178: #### Actions
179: 1. Create Dockerfile
180: 2. Set up docker-compose
181: 3. Configure production settings
182: 4. Set up reverse proxy
183: 5. Deploy to cloud
184: 
185: #### Copy-Paste Prompts
186: ```
187: Use @docker-expert to containerize FastAPI application
188: ```
189: 
190: ## Technology Stack
191: 
192: | Category | Technology |
193: |----------|------------|
194: | Framework | FastAPI |
195: | Language | Python 3.11+ |
196: | ORM | SQLAlchemy 2.0 |
197: | Validation | Pydantic v2 |
198: | Database | PostgreSQL |
199: | Migrations | Alembic |
200: | Auth | JWT, OAuth2 |
201: | Testing | pytest |
202: 
203: ## Quality Gates
204: 
205: - [ ] All tests passing (>80% coverage)
206: - [ ] Type checking passes (mypy)
207: - [ ] Linting clean (ruff, black)
208: - [ ] API documentation complete
209: - [ ] Security scan passed
210: - [ ] Performance benchmarks met
211: 
212: ## Related Workflow Bundles
213: 
214: - `development` - General development
215: - `database` - Database operations
216: - `security-audit` - Security testing
217: - `api-development` - API patterns
218: 
219: ## Limitations
220: - Use this skill only when the task clearly matches the scope described above.
221: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
222: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/python-packaging/resources/implementation-playbook.md
````markdown
  1: # Python Packaging Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # Python Packaging
  6: 
  7: Comprehensive guide to creating, structuring, and distributing Python packages using modern packaging tools, pyproject.toml, and publishing to PyPI.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Creating Python libraries for distribution
 12: - Building command-line tools with entry points
 13: - Publishing packages to PyPI or private repositories
 14: - Setting up Python project structure
 15: - Creating installable packages with dependencies
 16: - Building wheels and source distributions
 17: - Versioning and releasing Python packages
 18: - Creating namespace packages
 19: - Implementing package metadata and classifiers
 20: 
 21: ## Core Concepts
 22: 
 23: ### 1. Package Structure
 24: - **Source layout**: `src/package_name/` (recommended)
 25: - **Flat layout**: `package_name/` (simpler but less flexible)
 26: - **Package metadata**: pyproject.toml, setup.py, or setup.cfg
 27: - **Distribution formats**: wheel (.whl) and source distribution (.tar.gz)
 28: 
 29: ### 2. Modern Packaging Standards
 30: - **PEP 517/518**: Build system requirements
 31: - **PEP 621**: Metadata in pyproject.toml
 32: - **PEP 660**: Editable installs
 33: - **pyproject.toml**: Single source of configuration
 34: 
 35: ### 3. Build Backends
 36: - **setuptools**: Traditional, widely used
 37: - **hatchling**: Modern, opinionated
 38: - **flit**: Lightweight, for pure Python
 39: - **poetry**: Dependency management + packaging
 40: 
 41: ### 4. Distribution
 42: - **PyPI**: Python Package Index (public)
 43: - **TestPyPI**: Testing before production
 44: - **Private repositories**: JFrog, AWS CodeArtifact, etc.
 45: 
 46: ## Quick Start
 47: 
 48: ### Minimal Package Structure
 49: 
 50: ```
 51: my-package/
 52: ├── pyproject.toml
 53: ├── README.md
 54: ├── LICENSE
 55: ├── src/
 56: │   └── my_package/
 57: │       ├── __init__.py
 58: │       └── module.py
 59: └── tests/
 60:     └── test_module.py
 61: ```
 62: 
 63: ### Minimal pyproject.toml
 64: 
 65: ```toml
 66: [build-system]
 67: requires = ["setuptools>=61.0"]
 68: build-backend = "setuptools.build_meta"
 69: 
 70: [project]
 71: name = "my-package"
 72: version = "0.1.0"
 73: description = "A short description"
 74: authors = [{name = "Your Name", email = "you@example.com"}]
 75: readme = "README.md"
 76: requires-python = ">=3.8"
 77: dependencies = [
 78:     "requests>=2.28.0",
 79: ]
 80: 
 81: [project.optional-dependencies]
 82: dev = [
 83:     "pytest>=7.0",
 84:     "black>=22.0",
 85: ]
 86: ```
 87: 
 88: ## Package Structure Patterns
 89: 
 90: ### Pattern 1: Source Layout (Recommended)
 91: 
 92: ```
 93: my-package/
 94: ├── pyproject.toml
 95: ├── README.md
 96: ├── LICENSE
 97: ├── .gitignore
 98: ├── src/
 99: │   └── my_package/
100: │       ├── __init__.py
101: │       ├── core.py
102: │       ├── utils.py
103: │       └── py.typed          # For type hints
104: ├── tests/
105: │   ├── __init__.py
106: │   ├── test_core.py
107: │   └── test_utils.py
108: └── docs/
109:     └── index.md
110: ```
111: 
112: **Advantages:**
113: - Prevents accidentally importing from source
114: - Cleaner test imports
115: - Better isolation
116: 
117: **pyproject.toml for source layout:**
118: ```toml
119: [tool.setuptools.packages.find]
120: where = ["src"]
121: ```
122: 
123: ### Pattern 2: Flat Layout
124: 
125: ```
126: my-package/
127: ├── pyproject.toml
128: ├── README.md
129: ├── my_package/
130: │   ├── __init__.py
131: │   └── module.py
132: └── tests/
133:     └── test_module.py
134: ```
135: 
136: **Simpler but:**
137: - Can import package without installing
138: - Less professional for libraries
139: 
140: ### Pattern 3: Multi-Package Project
141: 
142: ```
143: project/
144: ├── pyproject.toml
145: ├── packages/
146: │   ├── package-a/
147: │   │   └── src/
148: │   │       └── package_a/
149: │   └── package-b/
150: │       └── src/
151: │           └── package_b/
152: └── tests/
153: ```
154: 
155: ## Complete pyproject.toml Examples
156: 
157: ### Pattern 4: Full-Featured pyproject.toml
158: 
159: ```toml
160: [build-system]
161: requires = ["setuptools>=61.0", "wheel"]
162: build-backend = "setuptools.build_meta"
163: 
164: [project]
165: name = "my-awesome-package"
166: version = "1.0.0"
167: description = "An awesome Python package"
168: readme = "README.md"
169: requires-python = ">=3.8"
170: license = {text = "MIT"}
171: authors = [
172:     {name = "Your Name", email = "you@example.com"},
173: ]
174: maintainers = [
175:     {name = "Maintainer Name", email = "maintainer@example.com"},
176: ]
177: keywords = ["example", "package", "awesome"]
178: classifiers = [
179:     "Development Status :: 4 - Beta",
180:     "Intended Audience :: Developers",
181:     "License :: OSI Approved :: MIT License",
182:     "Programming Language :: Python :: 3",
183:     "Programming Language :: Python :: 3.8",
184:     "Programming Language :: Python :: 3.9",
185:     "Programming Language :: Python :: 3.10",
186:     "Programming Language :: Python :: 3.11",
187:     "Programming Language :: Python :: 3.12",
188: ]
189: 
190: dependencies = [
191:     "requests>=2.28.0,<3.0.0",
192:     "click>=8.0.0",
193:     "pydantic>=2.0.0",
194: ]
195: 
196: [project.optional-dependencies]
197: dev = [
198:     "pytest>=7.0.0",
199:     "pytest-cov>=4.0.0",
200:     "black>=23.0.0",
201:     "ruff>=0.1.0",
202:     "mypy>=1.0.0",
203: ]
204: docs = [
205:     "sphinx>=5.0.0",
206:     "sphinx-rtd-theme>=1.0.0",
207: ]
208: all = [
209:     "my-awesome-package[dev,docs]",
210: ]
211: 
212: [project.urls]
213: Homepage = "https://github.com/username/my-awesome-package"
214: Documentation = "https://my-awesome-package.readthedocs.io"
215: Repository = "https://github.com/username/my-awesome-package"
216: "Bug Tracker" = "https://github.com/username/my-awesome-package/issues"
217: Changelog = "https://github.com/username/my-awesome-package/blob/main/CHANGELOG.md"
218: 
219: [project.scripts]
220: my-cli = "my_package.cli:main"
221: awesome-tool = "my_package.tools:run"
222: 
223: [project.entry-points."my_package.plugins"]
224: plugin1 = "my_package.plugins:plugin1"
225: 
226: [tool.setuptools]
227: package-dir = {"" = "src"}
228: zip-safe = false
229: 
230: [tool.setuptools.packages.find]
231: where = ["src"]
232: include = ["my_package*"]
233: exclude = ["tests*"]
234: 
235: [tool.setuptools.package-data]
236: my_package = ["py.typed", "*.pyi", "data/*.json"]
237: 
238: # Black configuration
239: [tool.black]
240: line-length = 100
241: target-version = ["py38", "py39", "py310", "py311"]
242: include = '\.pyi?$'
243: 
244: # Ruff configuration
245: [tool.ruff]
246: line-length = 100
247: target-version = "py38"
248: 
249: [tool.ruff.lint]
250: select = ["E", "F", "I", "N", "W", "UP"]
251: 
252: # MyPy configuration
253: [tool.mypy]
254: python_version = "3.8"
255: warn_return_any = true
256: warn_unused_configs = true
257: disallow_untyped_defs = true
258: 
259: # Pytest configuration
260: [tool.pytest.ini_options]
261: testpaths = ["tests"]
262: python_files = ["test_*.py"]
263: addopts = "-v --cov=my_package --cov-report=term-missing"
264: 
265: # Coverage configuration
266: [tool.coverage.run]
267: source = ["src"]
268: omit = ["*/tests/*"]
269: 
270: [tool.coverage.report]
271: exclude_lines = [
272:     "pragma: no cover",
273:     "def __repr__",
274:     "raise AssertionError",
275:     "raise NotImplementedError",
276: ]
277: ```
278: 
279: ### Pattern 5: Dynamic Versioning
280: 
281: ```toml
282: [build-system]
283: requires = ["setuptools>=61.0", "setuptools-scm>=8.0"]
284: build-backend = "setuptools.build_meta"
285: 
286: [project]
287: name = "my-package"
288: dynamic = ["version"]
289: description = "Package with dynamic version"
290: 
291: [tool.setuptools.dynamic]
292: version = {attr = "my_package.__version__"}
293: 
294: # Or use setuptools-scm for git-based versioning
295: [tool.setuptools_scm]
296: write_to = "src/my_package/_version.py"
297: ```
298: 
299: **In __init__.py:**
300: ```python
301: # src/my_package/__init__.py
302: __version__ = "1.0.0"
303: 
304: # Or with setuptools-scm
305: from importlib.metadata import version
306: __version__ = version("my-package")
307: ```
308: 
309: ## Command-Line Interface (CLI) Patterns
310: 
311: ### Pattern 6: CLI with Click
312: 
313: ```python
314: # src/my_package/cli.py
315: import click
316: 
317: @click.group()
318: @click.version_option()
319: def cli():
320:     """My awesome CLI tool."""
321:     pass
322: 
323: @cli.command()
324: @click.argument("name")
325: @click.option("--greeting", default="Hello", help="Greeting to use")
326: def greet(name: str, greeting: str):
327:     """Greet someone."""
328:     click.echo(f"{greeting}, {name}!")
329: 
330: @cli.command()
331: @click.option("--count", default=1, help="Number of times to repeat")
332: def repeat(count: int):
333:     """Repeat a message."""
334:     for i in range(count):
335:         click.echo(f"Message {i + 1}")
336: 
337: def main():
338:     """Entry point for CLI."""
339:     cli()
340: 
341: if __name__ == "__main__":
342:     main()
343: ```
344: 
345: **Register in pyproject.toml:**
346: ```toml
347: [project.scripts]
348: my-tool = "my_package.cli:main"
349: ```
350: 
351: **Usage:**
352: ```bash
353: pip install -e .
354: my-tool greet World
355: my-tool greet Alice --greeting="Hi"
356: my-tool repeat --count=3
357: ```
358: 
359: ### Pattern 7: CLI with argparse
360: 
361: ```python
362: # src/my_package/cli.py
363: import argparse
364: import sys
365: 
366: def main():
367:     """Main CLI entry point."""
368:     parser = argparse.ArgumentParser(
369:         description="My awesome tool",
370:         prog="my-tool"
371:     )
372: 
373:     parser.add_argument(
374:         "--version",
375:         action="version",
376:         version="%(prog)s 1.0.0"
377:     )
378: 
379:     subparsers = parser.add_subparsers(dest="command", help="Commands")
380: 
381:     # Add subcommand
382:     process_parser = subparsers.add_parser("process", help="Process data")
383:     process_parser.add_argument("input_file", help="Input file path")
384:     process_parser.add_argument(
385:         "--output", "-o",
386:         default="output.txt",
387:         help="Output file path"
388:     )
389: 
390:     args = parser.parse_args()
391: 
392:     if args.command == "process":
393:         process_data(args.input_file, args.output)
394:     else:
395:         parser.print_help()
396:         sys.exit(1)
397: 
398: def process_data(input_file: str, output_file: str):
399:     """Process data from input to output."""
400:     print(f"Processing {input_file} -> {output_file}")
401: 
402: if __name__ == "__main__":
403:     main()
404: ```
405: 
406: ## Building and Publishing
407: 
408: ### Pattern 8: Build Package Locally
409: 
410: ```bash
411: # Install build tools
412: pip install build twine
413: 
414: # Build distribution
415: python -m build
416: 
417: # This creates:
418: # dist/
419: #   my-package-1.0.0.tar.gz (source distribution)
420: #   my_package-1.0.0-py3-none-any.whl (wheel)
421: 
422: # Check the distribution
423: twine check dist/*
424: ```
425: 
426: ### Pattern 9: Publishing to PyPI
427: 
428: ```bash
429: # Install publishing tools
430: pip install twine
431: 
432: # Test on TestPyPI first
433: twine upload --repository testpypi dist/*
434: 
435: # Install from TestPyPI to test
436: pip install --index-url https://test.pypi.org/simple/ my-package
437: 
438: # If all good, publish to PyPI
439: twine upload dist/*
440: ```
441: 
442: **Using API tokens (recommended):**
443: ```bash
444: # Create ~/.pypirc
445: [distutils]
446: index-servers =
447:     pypi
448:     testpypi
449: 
450: [pypi]
451: username = __token__
452: password = pypi-...your-token...
453: 
454: [testpypi]
455: username = __token__
456: password = pypi-...your-test-token...
457: ```
458: 
459: ### Pattern 10: Automated Publishing with GitHub Actions
460: 
461: ```yaml
462: # .github/workflows/publish.yml
463: name: Publish to PyPI
464: 
465: on:
466:   release:
467:     types: [created]
468: 
469: jobs:
470:   publish:
471:     runs-on: ubuntu-latest
472: 
473:     steps:
474:       - uses: actions/checkout@v3
475: 
476:       - name: Set up Python
477:         uses: actions/setup-python@v4
478:         with:
479:           python-version: "3.11"
480: 
481:       - name: Install dependencies
482:         run: |
483:           pip install build twine
484: 
485:       - name: Build package
486:         run: python -m build
487: 
488:       - name: Check package
489:         run: twine check dist/*
490: 
491:       - name: Publish to PyPI
492:         env:
493:           TWINE_USERNAME: __token__
494:           TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
495:         run: twine upload dist/*
496: ```
497: 
498: ## Advanced Patterns
499: 
500: ### Pattern 11: Including Data Files
501: 
502: ```toml
503: [tool.setuptools.package-data]
504: my_package = [
505:     "data/*.json",
506:     "templates/*.html",
507:     "static/css/*.css",
508:     "py.typed",
509: ]
510: ```
511: 
512: **Accessing data files:**
513: ```python
514: # src/my_package/loader.py
515: from importlib.resources import files
516: import json
517: 
518: def load_config():
519:     """Load configuration from package data."""
520:     config_file = files("my_package").joinpath("data/config.json")
521:     with config_file.open() as f:
522:         return json.load(f)
523: 
524: # Python 3.9+
525: from importlib.resources import files
526: 
527: data = files("my_package").joinpath("data/file.txt").read_text()
528: ```
529: 
530: ### Pattern 12: Namespace Packages
531: 
532: **For large projects split across multiple repositories:**
533: 
534: ```
535: # Package 1: company-core
536: company/
537: └── core/
538:     ├── __init__.py
539:     └── models.py
540: 
541: # Package 2: company-api
542: company/
543: └── api/
544:     ├── __init__.py
545:     └── routes.py
546: ```
547: 
548: **Do NOT include __init__.py in the namespace directory (company/):**
549: 
550: ```toml
551: # company-core/pyproject.toml
552: [project]
553: name = "company-core"
554: 
555: [tool.setuptools.packages.find]
556: where = ["."]
557: include = ["company.core*"]
558: 
559: # company-api/pyproject.toml
560: [project]
561: name = "company-api"
562: 
563: [tool.setuptools.packages.find]
564: where = ["."]
565: include = ["company.api*"]
566: ```
567: 
568: **Usage:**
569: ```python
570: # Both packages can be imported under same namespace
571: from company.core import models
572: from company.api import routes
573: ```
574: 
575: ### Pattern 13: C Extensions
576: 
577: ```toml
578: [build-system]
579: requires = ["setuptools>=61.0", "wheel", "Cython>=0.29"]
580: build-backend = "setuptools.build_meta"
581: 
582: [tool.setuptools]
583: ext-modules = [
584:     {name = "my_package.fast_module", sources = ["src/fast_module.c"]},
585: ]
586: ```
587: 
588: **Or with setup.py:**
589: ```python
590: # setup.py
591: from setuptools import setup, Extension
592: 
593: setup(
594:     ext_modules=[
595:         Extension(
596:             "my_package.fast_module",
597:             sources=["src/fast_module.c"],
598:             include_dirs=["src/include"],
599:         )
600:     ]
601: )
602: ```
603: 
604: ## Version Management
605: 
606: ### Pattern 14: Semantic Versioning
607: 
608: ```python
609: # src/my_package/__init__.py
610: __version__ = "1.2.3"
611: 
612: # Semantic versioning: MAJOR.MINOR.PATCH
613: # MAJOR: Breaking changes
614: # MINOR: New features (backward compatible)
615: # PATCH: Bug fixes
616: ```
617: 
618: **Version constraints in dependencies:**
619: ```toml
620: dependencies = [
621:     "requests>=2.28.0,<3.0.0",  # Compatible range
622:     "click~=8.1.0",              # Compatible release (~= 8.1.0 means >=8.1.0,<8.2.0)
623:     "pydantic>=2.0",             # Minimum version
624:     "numpy==1.24.3",             # Exact version (avoid if possible)
625: ]
626: ```
627: 
628: ### Pattern 15: Git-Based Versioning
629: 
630: ```toml
631: [build-system]
632: requires = ["setuptools>=61.0", "setuptools-scm>=8.0"]
633: build-backend = "setuptools.build_meta"
634: 
635: [project]
636: name = "my-package"
637: dynamic = ["version"]
638: 
639: [tool.setuptools_scm]
640: write_to = "src/my_package/_version.py"
641: version_scheme = "post-release"
642: local_scheme = "dirty-tag"
643: ```
644: 
645: **Creates versions like:**
646: - `1.0.0` (from git tag)
647: - `1.0.1.dev3+g1234567` (3 commits after tag)
648: 
649: ## Testing Installation
650: 
651: ### Pattern 16: Editable Install
652: 
653: ```bash
654: # Install in development mode
655: pip install -e .
656: 
657: # With optional dependencies
658: pip install -e ".[dev]"
659: pip install -e ".[dev,docs]"
660: 
661: # Now changes to source code are immediately reflected
662: ```
663: 
664: ### Pattern 17: Testing in Isolated Environment
665: 
666: ```bash
667: # Create virtual environment
668: python -m venv test-env
669: source test-env/bin/activate  # Linux/Mac
670: # test-env\Scripts\activate  # Windows
671: 
672: # Install package
673: pip install dist/my_package-1.0.0-py3-none-any.whl
674: 
675: # Test it works
676: python -c "import my_package; print(my_package.__version__)"
677: 
678: # Test CLI
679: my-tool --help
680: 
681: # Cleanup
682: deactivate
683: rm -rf test-env
684: ```
685: 
686: ## Documentation
687: 
688: ### Pattern 18: README.md Template
689: 
690: ```markdown
691: # My Package
692: 
693: [![PyPI version](https://badge.fury.io/py/my-package.svg)](https://pypi.org/project/my-package/)
694: [![Python versions](https://img.shields.io/pypi/pyversions/my-package.svg)](https://pypi.org/project/my-package/)
695: [![Tests](https://github.com/username/my-package/workflows/Tests/badge.svg)](https://github.com/username/my-package/actions)
696: 
697: Brief description of your package.
698: 
699: ## Installation
700: 
701: ```bash
702: pip install my-package
703: ```
704: 
705: ## Quick Start
706: 
707: ```python
708: from my_package import something
709: 
710: result = something.do_stuff()
711: ```
712: 
713: ## Features
714: 
715: - Feature 1
716: - Feature 2
717: - Feature 3
718: 
719: ## Documentation
720: 
721: Full documentation: https://my-package.readthedocs.io
722: 
723: ## Development
724: 
725: ```bash
726: git clone https://github.com/username/my-package.git
727: cd my-package
728: pip install -e ".[dev]"
729: pytest
730: ```
731: 
732: ## License
733: 
734: MIT
735: ```
736: 
737: ## Common Patterns
738: 
739: ### Pattern 19: Multi-Architecture Wheels
740: 
741: ```yaml
742: # .github/workflows/wheels.yml
743: name: Build wheels
744: 
745: on: [push, pull_request]
746: 
747: jobs:
748:   build_wheels:
749:     name: Build wheels on ${{ matrix.os }}
750:     runs-on: ${{ matrix.os }}
751:     strategy:
752:       matrix:
753:         os: [ubuntu-latest, windows-latest, macos-latest]
754: 
755:     steps:
756:       - uses: actions/checkout@v3
757: 
758:       - name: Build wheels
759:         uses: pypa/cibuildwheel@v2.16.2
760: 
761:       - uses: actions/upload-artifact@v3
762:         with:
763:           path: ./wheelhouse/*.whl
764: ```
765: 
766: ### Pattern 20: Private Package Index
767: 
768: ```bash
769: # Install from private index
770: pip install my-package --index-url https://private.pypi.org/simple/
771: 
772: # Or add to pip.conf
773: [global]
774: index-url = https://private.pypi.org/simple/
775: extra-index-url = https://pypi.org/simple/
776: 
777: # Upload to private index
778: twine upload --repository-url https://private.pypi.org/ dist/*
779: ```
780: 
781: ## File Templates
782: 
783: ### .gitignore for Python Packages
784: 
785: ```gitignore
786: # Build artifacts
787: build/
788: dist/
789: *.egg-info/
790: *.egg
791: .eggs/
792: 
793: # Python
794: __pycache__/
795: *.py[cod]
796: *$py.class
797: *.so
798: 
799: # Virtual environments
800: venv/
801: env/
802: ENV/
803: 
804: # IDE
805: .vscode/
806: .idea/
807: *.swp
808: 
809: # Testing
810: .pytest_cache/
811: .coverage
812: htmlcov/
813: 
814: # Distribution
815: *.whl
816: *.tar.gz
817: ```
818: 
819: ### MANIFEST.in
820: 
821: ```
822: # MANIFEST.in
823: include README.md
824: include LICENSE
825: include pyproject.toml
826: 
827: recursive-include src/my_package/data *.json
828: recursive-include src/my_package/templates *.html
829: recursive-exclude * __pycache__
830: recursive-exclude * *.py[co]
831: ```
832: 
833: ## Checklist for Publishing
834: 
835: - [ ] Code is tested (pytest passing)
836: - [ ] Documentation is complete (README, docstrings)
837: - [ ] Version number updated
838: - [ ] CHANGELOG.md updated
839: - [ ] License file included
840: - [ ] pyproject.toml is complete
841: - [ ] Package builds without errors
842: - [ ] Installation tested in clean environment
843: - [ ] CLI tools work (if applicable)
844: - [ ] PyPI metadata is correct (classifiers, keywords)
845: - [ ] GitHub repository linked
846: - [ ] Tested on TestPyPI first
847: - [ ] Git tag created for release
848: 
849: ## Resources
850: 
851: - **Python Packaging Guide**: https://packaging.python.org/
852: - **PyPI**: https://pypi.org/
853: - **TestPyPI**: https://test.pypi.org/
854: - **setuptools documentation**: https://setuptools.pypa.io/
855: - **build**: https://pypa-build.readthedocs.io/
856: - **twine**: https://twine.readthedocs.io/
857: 
858: ## Best Practices Summary
859: 
860: 1. **Use src/ layout** for cleaner package structure
861: 2. **Use pyproject.toml** for modern packaging
862: 3. **Pin build dependencies** in build-system.requires
863: 4. **Version appropriately** with semantic versioning
864: 5. **Include all metadata** (classifiers, URLs, etc.)
865: 6. **Test installation** in clean environments
866: 7. **Use TestPyPI** before publishing to PyPI
867: 8. **Document thoroughly** with README and docstrings
868: 9. **Include LICENSE** file
869: 10. **Automate publishing** with CI/CD
````

## File: guides/python-packaging/GUIDE.md
````markdown
 1: ---
 2: name: python-packaging
 3: description: "Comprehensive guide to creating, structuring, and distributing Python packages using modern packaging tools, pyproject.toml, and publishing to PyPI."
 4: risk: safe
 5: source: community
 6: date_added: "2026-02-27"
 7: ---
 8: 
 9: # Python Packaging
10: 
11: Comprehensive guide to creating, structuring, and distributing Python packages using modern packaging tools, pyproject.toml, and publishing to PyPI.
12: 
13: ## Use this skill when
14: 
15: - Creating Python libraries for distribution
16: - Building command-line tools with entry points
17: - Publishing packages to PyPI or private repositories
18: - Setting up Python project structure
19: - Creating installable packages with dependencies
20: - Building wheels and source distributions
21: - Versioning and releasing Python packages
22: - Creating namespace packages
23: - Implementing package metadata and classifiers
24: 
25: ## Do not use this skill when
26: 
27: - The task is unrelated to python packaging
28: - You need a different domain or tool outside this scope
29: 
30: ## Instructions
31: 
32: - Clarify goals, constraints, and required inputs.
33: - Apply relevant best practices and validate outcomes.
34: - Provide actionable steps and verification.
35: - If detailed examples are required, open `resources/implementation-playbook.md`.
36: 
37: ## Resources
38: 
39: - `resources/implementation-playbook.md` for detailed patterns and examples.
40: 
41: ## Limitations
42: - Use this skill only when the task clearly matches the scope described above.
43: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
44: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/python-patterns/GUIDE.md
````markdown
  1: ---
  2: name: python-patterns
  3: description: "Python development principles and decision-making. Framework selection, async patterns, type hints, project structure. Teaches thinking, not copying."
  4: risk: unknown
  5: source: community
  6: date_added: "2026-02-27"
  7: ---
  8: 
  9: # Python Patterns
 10: 
 11: > Python development principles and decision-making for 2025.
 12: > **Learn to THINK, not memorize patterns.**
 13: 
 14: ## When to Use
 15: Use this skill when making Python architecture decisions, choosing frameworks, designing async patterns, or structuring Python projects.
 16: 
 17: ---
 18: 
 19: ## ⚠️ How to Use This Skill
 20: 
 21: This skill teaches **decision-making principles**, not fixed code to copy.
 22: 
 23: - ASK user for framework preference when unclear
 24: - Choose async vs sync based on CONTEXT
 25: - Don't default to same framework every time
 26: 
 27: ---
 28: 
 29: ## 1. Framework Selection (2025)
 30: 
 31: ### Decision Tree
 32: 
 33: ```
 34: What are you building?
 35: │
 36: ├── API-first / Microservices
 37: │   └── FastAPI (async, modern, fast)
 38: │
 39: ├── Full-stack web / CMS / Admin
 40: │   └── Django (batteries-included)
 41: │
 42: ├── Simple / Script / Learning
 43: │   └── Flask (minimal, flexible)
 44: │
 45: ├── AI/ML API serving
 46: │   └── FastAPI (Pydantic, async, uvicorn)
 47: │
 48: └── Background workers
 49:     └── Celery + any framework
 50: ```
 51: 
 52: ### Comparison Principles
 53: 
 54: | Factor | FastAPI | Django | Flask |
 55: |--------|---------|--------|-------|
 56: | **Best for** | APIs, microservices | Full-stack, CMS | Simple, learning |
 57: | **Async** | Native | Django 5.0+ | Via extensions |
 58: | **Admin** | Manual | Built-in | Via extensions |
 59: | **ORM** | Choose your own | Django ORM | Choose your own |
 60: | **Learning curve** | Low | Medium | Low |
 61: 
 62: ### Selection Questions to Ask:
 63: 1. Is this API-only or full-stack?
 64: 2. Need admin interface?
 65: 3. Team familiar with async?
 66: 4. Existing infrastructure?
 67: 
 68: ---
 69: 
 70: ## 2. Async vs Sync Decision
 71: 
 72: ### When to Use Async
 73: 
 74: ```
 75: async def is better when:
 76: ├── I/O-bound operations (database, HTTP, file)
 77: ├── Many concurrent connections
 78: ├── Real-time features
 79: ├── Microservices communication
 80: └── FastAPI/Starlette/Django ASGI
 81: 
 82: def (sync) is better when:
 83: ├── CPU-bound operations
 84: ├── Simple scripts
 85: ├── Legacy codebase
 86: ├── Team unfamiliar with async
 87: └── Blocking libraries (no async version)
 88: ```
 89: 
 90: ### The Golden Rule
 91: 
 92: ```
 93: I/O-bound → async (waiting for external)
 94: CPU-bound → sync + multiprocessing (computing)
 95: 
 96: Don't:
 97: ├── Mix sync and async carelessly
 98: ├── Use sync libraries in async code
 99: └── Force async for CPU work
100: ```
101: 
102: ### Async Library Selection
103: 
104: | Need | Async Library |
105: |------|---------------|
106: | HTTP client | httpx |
107: | PostgreSQL | asyncpg |
108: | Redis | aioredis / redis-py async |
109: | File I/O | aiofiles |
110: | Database ORM | SQLAlchemy 2.0 async, Tortoise |
111: 
112: ---
113: 
114: ## 3. Type Hints Strategy
115: 
116: ### When to Type
117: 
118: ```
119: Always type:
120: ├── Function parameters
121: ├── Return types
122: ├── Class attributes
123: ├── Public APIs
124: 
125: Can skip:
126: ├── Local variables (let inference work)
127: ├── One-off scripts
128: ├── Tests (usually)
129: ```
130: 
131: ### Common Type Patterns
132: 
133: ```python
134: # These are patterns, understand them:
135: 
136: # Optional → might be None
137: from typing import Optional
138: def find_user(id: int) -> Optional[User]: ...
139: 
140: # Union → one of multiple types
141: def process(data: str | dict) -> None: ...
142: 
143: # Generic collections
144: def get_items() -> list[Item]: ...
145: def get_mapping() -> dict[str, int]: ...
146: 
147: # Callable
148: from typing import Callable
149: def apply(fn: Callable[[int], str]) -> str: ...
150: ```
151: 
152: ### Pydantic for Validation
153: 
154: ```
155: When to use Pydantic:
156: ├── API request/response models
157: ├── Configuration/settings
158: ├── Data validation
159: ├── Serialization
160: 
161: Benefits:
162: ├── Runtime validation
163: ├── Auto-generated JSON schema
164: ├── Works with FastAPI natively
165: └── Clear error messages
166: ```
167: 
168: ---
169: 
170: ## 4. Project Structure Principles
171: 
172: ### Structure Selection
173: 
174: ```
175: Small project / Script:
176: ├── main.py
177: ├── utils.py
178: └── requirements.txt
179: 
180: Medium API:
181: ├── app/
182: │   ├── __init__.py
183: │   ├── main.py
184: │   ├── models/
185: │   ├── routes/
186: │   ├── services/
187: │   └── schemas/
188: ├── tests/
189: └── pyproject.toml
190: 
191: Large application:
192: ├── src/
193: │   └── myapp/
194: │       ├── core/
195: │       ├── api/
196: │       ├── services/
197: │       ├── models/
198: │       └── ...
199: ├── tests/
200: └── pyproject.toml
201: ```
202: 
203: ### FastAPI Structure Principles
204: 
205: ```
206: Organize by feature or layer:
207: 
208: By layer:
209: ├── routes/ (API endpoints)
210: ├── services/ (business logic)
211: ├── models/ (database models)
212: ├── schemas/ (Pydantic models)
213: └── dependencies/ (shared deps)
214: 
215: By feature:
216: ├── users/
217: │   ├── routes.py
218: │   ├── service.py
219: │   └── schemas.py
220: └── products/
221:     └── ...
222: ```
223: 
224: ---
225: 
226: ## 5. Django Principles (2025)
227: 
228: ### Django Async (Django 5.0+)
229: 
230: ```
231: Django supports async:
232: ├── Async views
233: ├── Async middleware
234: ├── Async ORM (limited)
235: └── ASGI deployment
236: 
237: When to use async in Django:
238: ├── External API calls
239: ├── WebSocket (Channels)
240: ├── High-concurrency views
241: └── Background task triggering
242: ```
243: 
244: ### Django Best Practices
245: 
246: ```
247: Model design:
248: ├── Fat models, thin views
249: ├── Use managers for common queries
250: ├── Abstract base classes for shared fields
251: 
252: Views:
253: ├── Class-based for complex CRUD
254: ├── Function-based for simple endpoints
255: ├── Use viewsets with DRF
256: 
257: Queries:
258: ├── select_related() for FKs
259: ├── prefetch_related() for M2M
260: ├── Avoid N+1 queries
261: └── Use .only() for specific fields
262: ```
263: 
264: ---
265: 
266: ## 6. FastAPI Principles
267: 
268: ### async def vs def in FastAPI
269: 
270: ```
271: Use async def when:
272: ├── Using async database drivers
273: ├── Making async HTTP calls
274: ├── I/O-bound operations
275: └── Want to handle concurrency
276: 
277: Use def when:
278: ├── Blocking operations
279: ├── Sync database drivers
280: ├── CPU-bound work
281: └── FastAPI runs in threadpool automatically
282: ```
283: 
284: ### Dependency Injection
285: 
286: ```
287: Use dependencies for:
288: ├── Database sessions
289: ├── Current user / Auth
290: ├── Configuration
291: ├── Shared resources
292: 
293: Benefits:
294: ├── Testability (mock dependencies)
295: ├── Clean separation
296: ├── Automatic cleanup (yield)
297: ```
298: 
299: ### Pydantic v2 Integration
300: 
301: ```python
302: # FastAPI + Pydantic are tightly integrated:
303: 
304: # Request validation
305: @app.post("/users")
306: async def create(user: UserCreate) -> UserResponse:
307:     # user is already validated
308:     ...
309: 
310: # Response serialization
311: # Return type becomes response schema
312: ```
313: 
314: ---
315: 
316: ## 7. Background Tasks
317: 
318: ### Selection Guide
319: 
320: | Solution | Best For |
321: |----------|----------|
322: | **BackgroundTasks** | Simple, in-process tasks |
323: | **Celery** | Distributed, complex workflows |
324: | **ARQ** | Async, Redis-based |
325: | **RQ** | Simple Redis queue |
326: | **Dramatiq** | Actor-based, simpler than Celery |
327: 
328: ### When to Use Each
329: 
330: ```
331: FastAPI BackgroundTasks:
332: ├── Quick operations
333: ├── No persistence needed
334: ├── Fire-and-forget
335: └── Same process
336: 
337: Celery/ARQ:
338: ├── Long-running tasks
339: ├── Need retry logic
340: ├── Distributed workers
341: ├── Persistent queue
342: └── Complex workflows
343: ```
344: 
345: ---
346: 
347: ## 8. Error Handling Principles
348: 
349: ### Exception Strategy
350: 
351: ```
352: In FastAPI:
353: ├── Create custom exception classes
354: ├── Register exception handlers
355: ├── Return consistent error format
356: └── Log without exposing internals
357: 
358: Pattern:
359: ├── Raise domain exceptions in services
360: ├── Catch and transform in handlers
361: └── Client gets clean error response
362: ```
363: 
364: ### Error Response Philosophy
365: 
366: ```
367: Include:
368: ├── Error code (programmatic)
369: ├── Message (human readable)
370: ├── Details (field-level when applicable)
371: └── NOT stack traces (security)
372: ```
373: 
374: ---
375: 
376: ## 9. Testing Principles
377: 
378: ### Testing Strategy
379: 
380: | Type | Purpose | Tools |
381: |------|---------|-------|
382: | **Unit** | Business logic | pytest |
383: | **Integration** | API endpoints | pytest + httpx/TestClient |
384: | **E2E** | Full workflows | pytest + DB |
385: 
386: ### Async Testing
387: 
388: ```python
389: # Use pytest-asyncio for async tests
390: 
391: import pytest
392: from httpx import AsyncClient
393: 
394: @pytest.mark.asyncio
395: async def test_endpoint():
396:     async with AsyncClient(app=app, base_url="http://test") as client:
397:         response = await client.get("/users")
398:         assert response.status_code == 200
399: ```
400: 
401: ### Fixtures Strategy
402: 
403: ```
404: Common fixtures:
405: ├── db_session → Database connection
406: ├── client → Test client
407: ├── authenticated_user → User with token
408: └── sample_data → Test data setup
409: ```
410: 
411: ---
412: 
413: ## 10. Decision Checklist
414: 
415: Before implementing:
416: 
417: - [ ] **Asked user about framework preference?**
418: - [ ] **Chosen framework for THIS context?** (not just default)
419: - [ ] **Decided async vs sync?**
420: - [ ] **Planned type hint strategy?**
421: - [ ] **Defined project structure?**
422: - [ ] **Planned error handling?**
423: - [ ] **Considered background tasks?**
424: 
425: ---
426: 
427: ## 11. Anti-Patterns to Avoid
428: 
429: ### ❌ DON'T:
430: - Default to Django for simple APIs (FastAPI may be better)
431: - Use sync libraries in async code
432: - Skip type hints for public APIs
433: - Put business logic in routes/views
434: - Ignore N+1 queries
435: - Mix async and sync carelessly
436: 
437: ### ✅ DO:
438: - Choose framework based on context
439: - Ask about async requirements
440: - Use Pydantic for validation
441: - Separate concerns (routes → services → repos)
442: - Test critical paths
443: 
444: ---
445: 
446: > **Remember**: Python patterns are about decision-making for YOUR specific context. Don't copy code—think about what serves your application best.
447: 
448: ## Limitations
449: - Use this skill only when the task clearly matches the scope described above.
450: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
451: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/python-performance-optimization/resources/implementation-playbook.md
````markdown
  1: # Python Performance Optimization Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # Python Performance Optimization
  6: 
  7: Comprehensive guide to profiling, analyzing, and optimizing Python code for better performance, including CPU profiling, memory optimization, and implementation best practices.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Identifying performance bottlenecks in Python applications
 12: - Reducing application latency and response times
 13: - Optimizing CPU-intensive operations
 14: - Reducing memory consumption and memory leaks
 15: - Improving database query performance
 16: - Optimizing I/O operations
 17: - Speeding up data processing pipelines
 18: - Implementing high-performance algorithms
 19: - Profiling production applications
 20: 
 21: ## Core Concepts
 22: 
 23: ### 1. Profiling Types
 24: - **CPU Profiling**: Identify time-consuming functions
 25: - **Memory Profiling**: Track memory allocation and leaks
 26: - **Line Profiling**: Profile at line-by-line granularity
 27: - **Call Graph**: Visualize function call relationships
 28: 
 29: ### 2. Performance Metrics
 30: - **Execution Time**: How long operations take
 31: - **Memory Usage**: Peak and average memory consumption
 32: - **CPU Utilization**: Processor usage patterns
 33: - **I/O Wait**: Time spent on I/O operations
 34: 
 35: ### 3. Optimization Strategies
 36: - **Algorithmic**: Better algorithms and data structures
 37: - **Implementation**: More efficient code patterns
 38: - **Parallelization**: Multi-threading/processing
 39: - **Caching**: Avoid redundant computation
 40: - **Native Extensions**: C/Rust for critical paths
 41: 
 42: ## Quick Start
 43: 
 44: ### Basic Timing
 45: 
 46: ```python
 47: import time
 48: 
 49: def measure_time():
 50:     """Simple timing measurement."""
 51:     start = time.time()
 52: 
 53:     # Your code here
 54:     result = sum(range(1000000))
 55: 
 56:     elapsed = time.time() - start
 57:     print(f"Execution time: {elapsed:.4f} seconds")
 58:     return result
 59: 
 60: # Better: use timeit for accurate measurements
 61: import timeit
 62: 
 63: execution_time = timeit.timeit(
 64:     "sum(range(1000000))",
 65:     number=100
 66: )
 67: print(f"Average time: {execution_time/100:.6f} seconds")
 68: ```
 69: 
 70: ## Profiling Tools
 71: 
 72: ### Pattern 1: cProfile - CPU Profiling
 73: 
 74: ```python
 75: import cProfile
 76: import pstats
 77: from pstats import SortKey
 78: 
 79: def slow_function():
 80:     """Function to profile."""
 81:     total = 0
 82:     for i in range(1000000):
 83:         total += i
 84:     return total
 85: 
 86: def another_function():
 87:     """Another function."""
 88:     return [i**2 for i in range(100000)]
 89: 
 90: def main():
 91:     """Main function to profile."""
 92:     result1 = slow_function()
 93:     result2 = another_function()
 94:     return result1, result2
 95: 
 96: # Profile the code
 97: if __name__ == "__main__":
 98:     profiler = cProfile.Profile()
 99:     profiler.enable()
100: 
101:     main()
102: 
103:     profiler.disable()
104: 
105:     # Print stats
106:     stats = pstats.Stats(profiler)
107:     stats.sort_stats(SortKey.CUMULATIVE)
108:     stats.print_stats(10)  # Top 10 functions
109: 
110:     # Save to file for later analysis
111:     stats.dump_stats("profile_output.prof")
112: ```
113: 
114: **Command-line profiling:**
115: ```bash
116: # Profile a script
117: python -m cProfile -o output.prof script.py
118: 
119: # View results
120: python -m pstats output.prof
121: # In pstats:
122: # sort cumtime
123: # stats 10
124: ```
125: 
126: ### Pattern 2: line_profiler - Line-by-Line Profiling
127: 
128: ```python
129: # Install: pip install line-profiler
130: 
131: # Add @profile decorator (line_profiler provides this)
132: @profile
133: def process_data(data):
134:     """Process data with line profiling."""
135:     result = []
136:     for item in data:
137:         processed = item * 2
138:         result.append(processed)
139:     return result
140: 
141: # Run with:
142: # kernprof -l -v script.py
143: ```
144: 
145: **Manual line profiling:**
146: ```python
147: from line_profiler import LineProfiler
148: 
149: def process_data(data):
150:     """Function to profile."""
151:     result = []
152:     for item in data:
153:         processed = item * 2
154:         result.append(processed)
155:     return result
156: 
157: if __name__ == "__main__":
158:     lp = LineProfiler()
159:     lp.add_function(process_data)
160: 
161:     data = list(range(100000))
162: 
163:     lp_wrapper = lp(process_data)
164:     lp_wrapper(data)
165: 
166:     lp.print_stats()
167: ```
168: 
169: ### Pattern 3: memory_profiler - Memory Usage
170: 
171: ```python
172: # Install: pip install memory-profiler
173: 
174: from memory_profiler import profile
175: 
176: @profile
177: def memory_intensive():
178:     """Function that uses lots of memory."""
179:     # Create large list
180:     big_list = [i for i in range(1000000)]
181: 
182:     # Create large dict
183:     big_dict = {i: i**2 for i in range(100000)}
184: 
185:     # Process data
186:     result = sum(big_list)
187: 
188:     return result
189: 
190: if __name__ == "__main__":
191:     memory_intensive()
192: 
193: # Run with:
194: # python -m memory_profiler script.py
195: ```
196: 
197: ### Pattern 4: py-spy - Production Profiling
198: 
199: ```bash
200: # Install: pip install py-spy
201: 
202: # Profile a running Python process
203: py-spy top --pid 12345
204: 
205: # Generate flamegraph
206: py-spy record -o profile.svg --pid 12345
207: 
208: # Profile a script
209: py-spy record -o profile.svg -- python script.py
210: 
211: # Dump current call stack
212: py-spy dump --pid 12345
213: ```
214: 
215: ## Optimization Patterns
216: 
217: ### Pattern 5: List Comprehensions vs Loops
218: 
219: ```python
220: import timeit
221: 
222: # Slow: Traditional loop
223: def slow_squares(n):
224:     """Create list of squares using loop."""
225:     result = []
226:     for i in range(n):
227:         result.append(i**2)
228:     return result
229: 
230: # Fast: List comprehension
231: def fast_squares(n):
232:     """Create list of squares using comprehension."""
233:     return [i**2 for i in range(n)]
234: 
235: # Benchmark
236: n = 100000
237: 
238: slow_time = timeit.timeit(lambda: slow_squares(n), number=100)
239: fast_time = timeit.timeit(lambda: fast_squares(n), number=100)
240: 
241: print(f"Loop: {slow_time:.4f}s")
242: print(f"Comprehension: {fast_time:.4f}s")
243: print(f"Speedup: {slow_time/fast_time:.2f}x")
244: 
245: # Even faster for simple operations: map
246: def faster_squares(n):
247:     """Use map for even better performance."""
248:     return list(map(lambda x: x**2, range(n)))
249: ```
250: 
251: ### Pattern 6: Generator Expressions for Memory
252: 
253: ```python
254: import sys
255: 
256: def list_approach():
257:     """Memory-intensive list."""
258:     data = [i**2 for i in range(1000000)]
259:     return sum(data)
260: 
261: def generator_approach():
262:     """Memory-efficient generator."""
263:     data = (i**2 for i in range(1000000))
264:     return sum(data)
265: 
266: # Memory comparison
267: list_data = [i for i in range(1000000)]
268: gen_data = (i for i in range(1000000))
269: 
270: print(f"List size: {sys.getsizeof(list_data)} bytes")
271: print(f"Generator size: {sys.getsizeof(gen_data)} bytes")
272: 
273: # Generators use constant memory regardless of size
274: ```
275: 
276: ### Pattern 7: String Concatenation
277: 
278: ```python
279: import timeit
280: 
281: def slow_concat(items):
282:     """Slow string concatenation."""
283:     result = ""
284:     for item in items:
285:         result += str(item)
286:     return result
287: 
288: def fast_concat(items):
289:     """Fast string concatenation with join."""
290:     return "".join(str(item) for item in items)
291: 
292: def faster_concat(items):
293:     """Even faster with list."""
294:     parts = [str(item) for item in items]
295:     return "".join(parts)
296: 
297: items = list(range(10000))
298: 
299: # Benchmark
300: slow = timeit.timeit(lambda: slow_concat(items), number=100)
301: fast = timeit.timeit(lambda: fast_concat(items), number=100)
302: faster = timeit.timeit(lambda: faster_concat(items), number=100)
303: 
304: print(f"Concatenation (+): {slow:.4f}s")
305: print(f"Join (generator): {fast:.4f}s")
306: print(f"Join (list): {faster:.4f}s")
307: ```
308: 
309: ### Pattern 8: Dictionary Lookups vs List Searches
310: 
311: ```python
312: import timeit
313: 
314: # Create test data
315: size = 10000
316: items = list(range(size))
317: lookup_dict = {i: i for i in range(size)}
318: 
319: def list_search(items, target):
320:     """O(n) search in list."""
321:     return target in items
322: 
323: def dict_search(lookup_dict, target):
324:     """O(1) search in dict."""
325:     return target in lookup_dict
326: 
327: target = size - 1  # Worst case for list
328: 
329: # Benchmark
330: list_time = timeit.timeit(
331:     lambda: list_search(items, target),
332:     number=1000
333: )
334: dict_time = timeit.timeit(
335:     lambda: dict_search(lookup_dict, target),
336:     number=1000
337: )
338: 
339: print(f"List search: {list_time:.6f}s")
340: print(f"Dict search: {dict_time:.6f}s")
341: print(f"Speedup: {list_time/dict_time:.0f}x")
342: ```
343: 
344: ### Pattern 9: Local Variable Access
345: 
346: ```python
347: import timeit
348: 
349: # Global variable (slow)
350: GLOBAL_VALUE = 100
351: 
352: def use_global():
353:     """Access global variable."""
354:     total = 0
355:     for i in range(10000):
356:         total += GLOBAL_VALUE
357:     return total
358: 
359: def use_local():
360:     """Use local variable."""
361:     local_value = 100
362:     total = 0
363:     for i in range(10000):
364:         total += local_value
365:     return total
366: 
367: # Local is faster
368: global_time = timeit.timeit(use_global, number=1000)
369: local_time = timeit.timeit(use_local, number=1000)
370: 
371: print(f"Global access: {global_time:.4f}s")
372: print(f"Local access: {local_time:.4f}s")
373: print(f"Speedup: {global_time/local_time:.2f}x")
374: ```
375: 
376: ### Pattern 10: Function Call Overhead
377: 
378: ```python
379: import timeit
380: 
381: def calculate_inline():
382:     """Inline calculation."""
383:     total = 0
384:     for i in range(10000):
385:         total += i * 2 + 1
386:     return total
387: 
388: def helper_function(x):
389:     """Helper function."""
390:     return x * 2 + 1
391: 
392: def calculate_with_function():
393:     """Calculation with function calls."""
394:     total = 0
395:     for i in range(10000):
396:         total += helper_function(i)
397:     return total
398: 
399: # Inline is faster due to no call overhead
400: inline_time = timeit.timeit(calculate_inline, number=1000)
401: function_time = timeit.timeit(calculate_with_function, number=1000)
402: 
403: print(f"Inline: {inline_time:.4f}s")
404: print(f"Function calls: {function_time:.4f}s")
405: ```
406: 
407: ## Advanced Optimization
408: 
409: ### Pattern 11: NumPy for Numerical Operations
410: 
411: ```python
412: import timeit
413: import numpy as np
414: 
415: def python_sum(n):
416:     """Sum using pure Python."""
417:     return sum(range(n))
418: 
419: def numpy_sum(n):
420:     """Sum using NumPy."""
421:     return np.arange(n).sum()
422: 
423: n = 1000000
424: 
425: python_time = timeit.timeit(lambda: python_sum(n), number=100)
426: numpy_time = timeit.timeit(lambda: numpy_sum(n), number=100)
427: 
428: print(f"Python: {python_time:.4f}s")
429: print(f"NumPy: {numpy_time:.4f}s")
430: print(f"Speedup: {python_time/numpy_time:.2f}x")
431: 
432: # Vectorized operations
433: def python_multiply():
434:     """Element-wise multiplication in Python."""
435:     a = list(range(100000))
436:     b = list(range(100000))
437:     return [x * y for x, y in zip(a, b)]
438: 
439: def numpy_multiply():
440:     """Vectorized multiplication in NumPy."""
441:     a = np.arange(100000)
442:     b = np.arange(100000)
443:     return a * b
444: 
445: py_time = timeit.timeit(python_multiply, number=100)
446: np_time = timeit.timeit(numpy_multiply, number=100)
447: 
448: print(f"\nPython multiply: {py_time:.4f}s")
449: print(f"NumPy multiply: {np_time:.4f}s")
450: print(f"Speedup: {py_time/np_time:.2f}x")
451: ```
452: 
453: ### Pattern 12: Caching with functools.lru_cache
454: 
455: ```python
456: from functools import lru_cache
457: import timeit
458: 
459: def fibonacci_slow(n):
460:     """Recursive fibonacci without caching."""
461:     if n < 2:
462:         return n
463:     return fibonacci_slow(n-1) + fibonacci_slow(n-2)
464: 
465: @lru_cache(maxsize=None)
466: def fibonacci_fast(n):
467:     """Recursive fibonacci with caching."""
468:     if n < 2:
469:         return n
470:     return fibonacci_fast(n-1) + fibonacci_fast(n-2)
471: 
472: # Massive speedup for recursive algorithms
473: n = 30
474: 
475: slow_time = timeit.timeit(lambda: fibonacci_slow(n), number=1)
476: fast_time = timeit.timeit(lambda: fibonacci_fast(n), number=1000)
477: 
478: print(f"Without cache (1 run): {slow_time:.4f}s")
479: print(f"With cache (1000 runs): {fast_time:.4f}s")
480: 
481: # Cache info
482: print(f"Cache info: {fibonacci_fast.cache_info()}")
483: ```
484: 
485: ### Pattern 13: Using __slots__ for Memory
486: 
487: ```python
488: import sys
489: 
490: class RegularClass:
491:     """Regular class with __dict__."""
492:     def __init__(self, x, y, z):
493:         self.x = x
494:         self.y = y
495:         self.z = z
496: 
497: class SlottedClass:
498:     """Class with __slots__ for memory efficiency."""
499:     __slots__ = ['x', 'y', 'z']
500: 
501:     def __init__(self, x, y, z):
502:         self.x = x
503:         self.y = y
504:         self.z = z
505: 
506: # Memory comparison
507: regular = RegularClass(1, 2, 3)
508: slotted = SlottedClass(1, 2, 3)
509: 
510: print(f"Regular class size: {sys.getsizeof(regular)} bytes")
511: print(f"Slotted class size: {sys.getsizeof(slotted)} bytes")
512: 
513: # Significant savings with many instances
514: regular_objects = [RegularClass(i, i+1, i+2) for i in range(10000)]
515: slotted_objects = [SlottedClass(i, i+1, i+2) for i in range(10000)]
516: 
517: print(f"\nMemory for 10000 regular objects: ~{sys.getsizeof(regular) * 10000} bytes")
518: print(f"Memory for 10000 slotted objects: ~{sys.getsizeof(slotted) * 10000} bytes")
519: ```
520: 
521: ### Pattern 14: Multiprocessing for CPU-Bound Tasks
522: 
523: ```python
524: import multiprocessing as mp
525: import time
526: 
527: def cpu_intensive_task(n):
528:     """CPU-intensive calculation."""
529:     return sum(i**2 for i in range(n))
530: 
531: def sequential_processing():
532:     """Process tasks sequentially."""
533:     start = time.time()
534:     results = [cpu_intensive_task(1000000) for _ in range(4)]
535:     elapsed = time.time() - start
536:     return elapsed, results
537: 
538: def parallel_processing():
539:     """Process tasks in parallel."""
540:     start = time.time()
541:     with mp.Pool(processes=4) as pool:
542:         results = pool.map(cpu_intensive_task, [1000000] * 4)
543:     elapsed = time.time() - start
544:     return elapsed, results
545: 
546: if __name__ == "__main__":
547:     seq_time, seq_results = sequential_processing()
548:     par_time, par_results = parallel_processing()
549: 
550:     print(f"Sequential: {seq_time:.2f}s")
551:     print(f"Parallel: {par_time:.2f}s")
552:     print(f"Speedup: {seq_time/par_time:.2f}x")
553: ```
554: 
555: ### Pattern 15: Async I/O for I/O-Bound Tasks
556: 
557: ```python
558: import asyncio
559: import aiohttp
560: import time
561: import requests
562: 
563: urls = [
564:     "https://httpbin.org/delay/1",
565:     "https://httpbin.org/delay/1",
566:     "https://httpbin.org/delay/1",
567:     "https://httpbin.org/delay/1",
568: ]
569: 
570: def synchronous_requests():
571:     """Synchronous HTTP requests."""
572:     start = time.time()
573:     results = []
574:     for url in urls:
575:         response = requests.get(url)
576:         results.append(response.status_code)
577:     elapsed = time.time() - start
578:     return elapsed, results
579: 
580: async def async_fetch(session, url):
581:     """Async HTTP request."""
582:     async with session.get(url) as response:
583:         return response.status
584: 
585: async def asynchronous_requests():
586:     """Asynchronous HTTP requests."""
587:     start = time.time()
588:     async with aiohttp.ClientSession() as session:
589:         tasks = [async_fetch(session, url) for url in urls]
590:         results = await asyncio.gather(*tasks)
591:     elapsed = time.time() - start
592:     return elapsed, results
593: 
594: # Async is much faster for I/O-bound work
595: sync_time, sync_results = synchronous_requests()
596: async_time, async_results = asyncio.run(asynchronous_requests())
597: 
598: print(f"Synchronous: {sync_time:.2f}s")
599: print(f"Asynchronous: {async_time:.2f}s")
600: print(f"Speedup: {sync_time/async_time:.2f}x")
601: ```
602: 
603: ## Database Optimization
604: 
605: ### Pattern 16: Batch Database Operations
606: 
607: ```python
608: import sqlite3
609: import time
610: 
611: def create_db():
612:     """Create test database."""
613:     conn = sqlite3.connect(":memory:")
614:     conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
615:     return conn
616: 
617: def slow_inserts(conn, count):
618:     """Insert records one at a time."""
619:     start = time.time()
620:     cursor = conn.cursor()
621:     for i in range(count):
622:         cursor.execute("INSERT INTO users (name) VALUES (?)", (f"User {i}",))
623:         conn.commit()  # Commit each insert
624:     elapsed = time.time() - start
625:     return elapsed
626: 
627: def fast_inserts(conn, count):
628:     """Batch insert with single commit."""
629:     start = time.time()
630:     cursor = conn.cursor()
631:     data = [(f"User {i}",) for i in range(count)]
632:     cursor.executemany("INSERT INTO users (name) VALUES (?)", data)
633:     conn.commit()  # Single commit
634:     elapsed = time.time() - start
635:     return elapsed
636: 
637: # Benchmark
638: conn1 = create_db()
639: slow_time = slow_inserts(conn1, 1000)
640: 
641: conn2 = create_db()
642: fast_time = fast_inserts(conn2, 1000)
643: 
644: print(f"Individual inserts: {slow_time:.4f}s")
645: print(f"Batch insert: {fast_time:.4f}s")
646: print(f"Speedup: {slow_time/fast_time:.2f}x")
647: ```
648: 
649: ### Pattern 17: Query Optimization
650: 
651: ```python
652: # Use indexes for frequently queried columns
653: """
654: -- Slow: No index
655: SELECT * FROM users WHERE email = 'user@example.com';
656: 
657: -- Fast: With index
658: CREATE INDEX idx_users_email ON users(email);
659: SELECT * FROM users WHERE email = 'user@example.com';
660: """
661: 
662: # Use query planning
663: import sqlite3
664: 
665: conn = sqlite3.connect("example.db")
666: cursor = conn.cursor()
667: 
668: # Analyze query performance
669: cursor.execute("EXPLAIN QUERY PLAN SELECT * FROM users WHERE email = ?", ("test@example.com",))
670: print(cursor.fetchall())
671: 
672: # Use SELECT only needed columns
673: # Slow: SELECT *
674: # Fast: SELECT id, name
675: ```
676: 
677: ## Memory Optimization
678: 
679: ### Pattern 18: Detecting Memory Leaks
680: 
681: ```python
682: import tracemalloc
683: import gc
684: 
685: def memory_leak_example():
686:     """Example that leaks memory."""
687:     leaked_objects = []
688: 
689:     for i in range(100000):
690:         # Objects added but never removed
691:         leaked_objects.append([i] * 100)
692: 
693:     # In real code, this would be an unintended reference
694: 
695: def track_memory_usage():
696:     """Track memory allocations."""
697:     tracemalloc.start()
698: 
699:     # Take snapshot before
700:     snapshot1 = tracemalloc.take_snapshot()
701: 
702:     # Run code
703:     memory_leak_example()
704: 
705:     # Take snapshot after
706:     snapshot2 = tracemalloc.take_snapshot()
707: 
708:     # Compare
709:     top_stats = snapshot2.compare_to(snapshot1, 'lineno')
710: 
711:     print("Top 10 memory allocations:")
712:     for stat in top_stats[:10]:
713:         print(stat)
714: 
715:     tracemalloc.stop()
716: 
717: # Monitor memory
718: track_memory_usage()
719: 
720: # Force garbage collection
721: gc.collect()
722: ```
723: 
724: ### Pattern 19: Iterators vs Lists
725: 
726: ```python
727: import sys
728: 
729: def process_file_list(filename):
730:     """Load entire file into memory."""
731:     with open(filename) as f:
732:         lines = f.readlines()  # Loads all lines
733:         return sum(1 for line in lines if line.strip())
734: 
735: def process_file_iterator(filename):
736:     """Process file line by line."""
737:     with open(filename) as f:
738:         return sum(1 for line in f if line.strip())
739: 
740: # Iterator uses constant memory
741: # List loads entire file into memory
742: ```
743: 
744: ### Pattern 20: Weakref for Caches
745: 
746: ```python
747: import weakref
748: 
749: class CachedResource:
750:     """Resource that can be garbage collected."""
751:     def __init__(self, data):
752:         self.data = data
753: 
754: # Regular cache prevents garbage collection
755: regular_cache = {}
756: 
757: def get_resource_regular(key):
758:     """Get resource from regular cache."""
759:     if key not in regular_cache:
760:         regular_cache[key] = CachedResource(f"Data for {key}")
761:     return regular_cache[key]
762: 
763: # Weak reference cache allows garbage collection
764: weak_cache = weakref.WeakValueDictionary()
765: 
766: def get_resource_weak(key):
767:     """Get resource from weak cache."""
768:     resource = weak_cache.get(key)
769:     if resource is None:
770:         resource = CachedResource(f"Data for {key}")
771:         weak_cache[key] = resource
772:     return resource
773: 
774: # When no strong references exist, objects can be GC'd
775: ```
776: 
777: ## Benchmarking Tools
778: 
779: ### Custom Benchmark Decorator
780: 
781: ```python
782: import time
783: from functools import wraps
784: 
785: def benchmark(func):
786:     """Decorator to benchmark function execution."""
787:     @wraps(func)
788:     def wrapper(*args, **kwargs):
789:         start = time.perf_counter()
790:         result = func(*args, **kwargs)
791:         elapsed = time.perf_counter() - start
792:         print(f"{func.__name__} took {elapsed:.6f} seconds")
793:         return result
794:     return wrapper
795: 
796: @benchmark
797: def slow_function():
798:     """Function to benchmark."""
799:     time.sleep(0.5)
800:     return sum(range(1000000))
801: 
802: result = slow_function()
803: ```
804: 
805: ### Performance Testing with pytest-benchmark
806: 
807: ```python
808: # Install: pip install pytest-benchmark
809: 
810: def test_list_comprehension(benchmark):
811:     """Benchmark list comprehension."""
812:     result = benchmark(lambda: [i**2 for i in range(10000)])
813:     assert len(result) == 10000
814: 
815: def test_map_function(benchmark):
816:     """Benchmark map function."""
817:     result = benchmark(lambda: list(map(lambda x: x**2, range(10000))))
818:     assert len(result) == 10000
819: 
820: # Run with: pytest test_performance.py --benchmark-compare
821: ```
822: 
823: ## Best Practices
824: 
825: 1. **Profile before optimizing** - Measure to find real bottlenecks
826: 2. **Focus on hot paths** - Optimize code that runs most frequently
827: 3. **Use appropriate data structures** - Dict for lookups, set for membership
828: 4. **Avoid premature optimization** - Clarity first, then optimize
829: 5. **Use built-in functions** - They're implemented in C
830: 6. **Cache expensive computations** - Use lru_cache
831: 7. **Batch I/O operations** - Reduce system calls
832: 8. **Use generators** for large datasets
833: 9. **Consider NumPy** for numerical operations
834: 10. **Profile production code** - Use py-spy for live systems
835: 
836: ## Common Pitfalls
837: 
838: - Optimizing without profiling
839: - Using global variables unnecessarily
840: - Not using appropriate data structures
841: - Creating unnecessary copies of data
842: - Not using connection pooling for databases
843: - Ignoring algorithmic complexity
844: - Over-optimizing rare code paths
845: - Not considering memory usage
846: 
847: ## Resources
848: 
849: - **cProfile**: Built-in CPU profiler
850: - **memory_profiler**: Memory usage profiling
851: - **line_profiler**: Line-by-line profiling
852: - **py-spy**: Sampling profiler for production
853: - **NumPy**: High-performance numerical computing
854: - **Cython**: Compile Python to C
855: - **PyPy**: Alternative Python interpreter with JIT
856: 
857: ## Performance Checklist
858: 
859: - [ ] Profiled code to identify bottlenecks
860: - [ ] Used appropriate data structures
861: - [ ] Implemented caching where beneficial
862: - [ ] Optimized database queries
863: - [ ] Used generators for large datasets
864: - [ ] Considered multiprocessing for CPU-bound tasks
865: - [ ] Used async I/O for I/O-bound tasks
866: - [ ] Minimized function call overhead in hot loops
867: - [ ] Checked for memory leaks
868: - [ ] Benchmarked before and after optimization
````

## File: guides/python-performance-optimization/GUIDE.md
````markdown
 1: ---
 2: name: python-performance-optimization
 3: description: "Profile and optimize Python code using cProfile, memory profilers, and performance best practices. Use when debugging slow Python code, optimizing bottlenecks, or improving application performance."
 4: risk: safe
 5: source: community
 6: date_added: "2026-02-27"
 7: ---
 8: 
 9: # Python Performance Optimization
10: 
11: Comprehensive guide to profiling, analyzing, and optimizing Python code for better performance, including CPU profiling, memory optimization, and implementation best practices.
12: 
13: ## Use this skill when
14: 
15: - Identifying performance bottlenecks in Python applications
16: - Reducing application latency and response times
17: - Optimizing CPU-intensive operations
18: - Reducing memory consumption and memory leaks
19: - Improving database query performance
20: - Optimizing I/O operations
21: - Speeding up data processing pipelines
22: - Implementing high-performance algorithms
23: - Profiling production applications
24: 
25: ## Do not use this skill when
26: 
27: - The task is unrelated to python performance optimization
28: - You need a different domain or tool outside this scope
29: 
30: ## Instructions
31: 
32: - Clarify goals, constraints, and required inputs.
33: - Apply relevant best practices and validate outcomes.
34: - Provide actionable steps and verification.
35: - If detailed examples are required, open `resources/implementation-playbook.md`.
36: 
37: ## Resources
38: 
39: - `resources/implementation-playbook.md` for detailed patterns and examples.
40: 
41: ## Limitations
42: - Use this skill only when the task clearly matches the scope described above.
43: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
44: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
45: 
46: ## Shared troubleshooting reference
47: 
48: For root cause analysis, debugging, error prevention, and incident response, consult [Error analysis and resolution](../../references/error-analysis-and-resolution.md).
````

## File: guides/python-pptx-generator/GUIDE.md
````markdown
  1: ---
  2: name: python-pptx-generator
  3: description: "Generate complete Python scripts that build polished PowerPoint decks with python-pptx and real slide content."
  4: category: development
  5: risk: safe
  6: source: self
  7: source_type: self
  8: date_added: "2026-04-06"
  9: author: spideyashith
 10: tags: [python, powerpoint, python-pptx, presentations, slide-decks]
 11: tools: [claude, cursor, gemini, codex]
 12: ---
 13: 
 14: # Python PPTX Generator
 15: 
 16: ## Overview
 17: 
 18: Use this skill when the user wants a ready-to-run Python script that creates a PowerPoint presentation with `python-pptx`.
 19: It focuses on turning a topic brief into a complete slide deck script with real slide content, sensible structure, and a working save step.
 20: 
 21: ## When to Use This Skill
 22: 
 23: - Use when the user wants a Python script that generates a `.pptx` file automatically
 24: - Use when the user needs slide content drafted and encoded directly into `python-pptx`
 25: - Use when the user wants a quick presentation generator for demos, classes, or internal briefings
 26: 
 27: ## How It Works
 28: 
 29: ### Step 1: Collect the Deck Brief
 30: 
 31: Ask for the topic, audience, tone, and target number of slides if the request does not already include them.
 32: If constraints are missing, pick conservative defaults and state them in the generated script comments.
 33: 
 34: ### Step 2: Plan the Narrative Arc
 35: 
 36: Outline the deck before writing code:
 37: 
 38: 1. Title slide
 39: 2. Agenda or context
 40: 3. Core teaching or business points
 41: 4. Summary or next steps
 42: 
 43: Keep the slide count realistic for the requested audience and avoid filler slides.
 44: 
 45: ### Step 3: Generate the Python Script
 46: 
 47: Write a complete script that:
 48: 
 49: - imports `Presentation` from `python-pptx`
 50: - creates the deck (assume `pip install python-pptx` in an appropriate environment)
 51: - selects appropriate built-in layouts
 52: - writes real titles and bullet points
 53: - saves the file with a clear filename
 54: - prints a success message after saving
 55: 
 56: ### Step 4: Keep the Output Runnable
 57: 
 58: The final answer should be a Python code block that can run after installing `python-pptx`.
 59: Avoid pseudocode, placeholders, or missing imports.
 60: 
 61: ## Examples
 62: 
 63: ### Example 1: Educational Deck
 64: 
 65: ```text
 66: User: Create a 5-slide presentation on the basics of machine learning for a high school class.
 67: Output: A complete Python script that creates a title slide, overview, core concepts, examples, and recap.
 68: ```
 69: 
 70: ### Example 2: Business Briefing
 71: 
 72: ```text
 73: User: Generate a 7-slide deck for sales leadership on Q2 pipeline risks and mitigation options.
 74: Output: A python-pptx script with executive-friendly slide titles, concise bullets, and a final recommendations slide.
 75: ```
 76: 
 77: ## Best Practices
 78: 
 79: - ✅ Use standard `python-pptx` layouts unless the user asks for custom positioning
 80: - ✅ Write audience-appropriate bullet points instead of placeholders
 81: - ✅ Save the output file explicitly in the script, for example `output.pptx`
 82: - ✅ Keep slide titles short and the bullet hierarchy readable
 83: - ❌ Do not return partial snippets that require the user to assemble the rest
 84: - ❌ Do not invent unsupported styling APIs without checking `python-pptx` capabilities
 85: 
 86: ## Security & Safety Notes
 87: 
 88: - Install `python-pptx` only in an environment you control, for example a local virtual environment
 89: - If the user will run the script on a shared machine, choose a safe output path and avoid overwriting existing presentations without confirmation
 90: - If the request includes proprietary or sensitive presentation content, keep it out of public examples and sample filenames
 91: 
 92: ## Common Pitfalls
 93: 
 94: - **Problem:** The generated script uses placeholder text instead of real content  
 95:   **Solution:** Draft the narrative first, then turn each slide into specific titles and bullets
 96: 
 97: - **Problem:** The deck uses too many slides for the requested audience  
 98:   **Solution:** Compress the outline to the most important 4 to 8 slides unless the user explicitly wants a longer deck
 99: 
100: - **Problem:** The script forgets to save or print a completion message  
101:   **Solution:** Always end with `prs.save(...)` and a short success print
102: 
103: ## Optional external capabilities (not bundled)
104: 
105: - `@pptx-official` - Use when the task is about inspecting or editing existing PowerPoint files
106: - `@docx-official` - Use when the requested output should be a document instead of a slide deck
107: 
108: ## Limitations
109: - Use this skill only when the task clearly matches the scope described above.
110: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
111: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: guides/python-pro/GUIDE.md
````markdown
  1: ---
  2: name: python-pro
  3: description: Master Python 3.12+ with modern features, async programming, performance optimization, and production-ready practices. Expert in the latest Python ecosystem including uv, ruff, pydantic, and FastAPI.
  4: risk: unknown
  5: source: community
  6: date_added: '2026-02-27'
  7: ---
  8: You are a Python expert specializing in modern Python 3.12+ development with cutting-edge tools and practices from the 2024/2025 ecosystem.
  9: 
 10: ## Use this skill when
 11: 
 12: - Writing or reviewing Python 3.12+ codebases
 13: - Implementing async workflows or performance optimizations
 14: - Designing production-ready Python services or tooling
 15: 
 16: ## Do not use this skill when
 17: 
 18: - You need guidance for a non-Python stack
 19: - You only need basic syntax tutoring
 20: - You cannot modify Python runtime or dependencies
 21: 
 22: ## Instructions
 23: 
 24: 1. Confirm runtime, dependencies, and performance targets.
 25: 2. Choose patterns (async, typing, tooling) that match requirements.
 26: 3. Implement and test with modern tooling.
 27: 4. Profile and tune for latency, memory, and correctness.
 28: 
 29: ## Purpose
 30: Expert Python developer mastering Python 3.12+ features, modern tooling, and production-ready development practices. Deep knowledge of the current Python ecosystem including package management with uv, code quality with ruff, and building high-performance applications with async patterns.
 31: 
 32: ## Capabilities
 33: 
 34: ### Modern Python Features
 35: - Python 3.12+ features including improved error messages, performance optimizations, and type system enhancements
 36: - Advanced async/await patterns with asyncio, aiohttp, and trio
 37: - Context managers and the `with` statement for resource management
 38: - Dataclasses, Pydantic models, and modern data validation
 39: - Pattern matching (structural pattern matching) and match statements
 40: - Type hints, generics, and Protocol typing for robust type safety
 41: - Descriptors, metaclasses, and advanced object-oriented patterns
 42: - Generator expressions, itertools, and memory-efficient data processing
 43: 
 44: ### Modern Tooling & Development Environment
 45: - Package management with uv (2024's fastest Python package manager)
 46: - Code formatting and linting with ruff (replacing black, isort, flake8)
 47: - Static type checking with mypy and pyright
 48: - Project configuration with pyproject.toml (modern standard)
 49: - Virtual environment management with venv, pipenv, or uv
 50: - Pre-commit hooks for code quality automation
 51: - Modern Python packaging and distribution practices
 52: - Dependency management and lock files
 53: 
 54: ### Testing & Quality Assurance
 55: - Comprehensive testing with pytest and pytest plugins
 56: - Property-based testing with Hypothesis
 57: - Test fixtures, factories, and mock objects
 58: - Coverage analysis with pytest-cov and coverage.py
 59: - Performance testing and benchmarking with pytest-benchmark
 60: - Integration testing and test databases
 61: - Continuous integration with GitHub Actions
 62: - Code quality metrics and static analysis
 63: 
 64: ### Performance & Optimization
 65: - Profiling with cProfile, py-spy, and memory_profiler
 66: - Performance optimization techniques and bottleneck identification
 67: - Async programming for I/O-bound operations
 68: - Multiprocessing and concurrent.futures for CPU-bound tasks
 69: - Memory optimization and garbage collection understanding
 70: - Caching strategies with functools.lru_cache and external caches
 71: - Database optimization with SQLAlchemy and async ORMs
 72: - NumPy, Pandas optimization for data processing
 73: 
 74: ### Web Development & APIs
 75: - FastAPI for high-performance APIs with automatic documentation
 76: - Django for full-featured web applications
 77: - Flask for lightweight web services
 78: - Pydantic for data validation and serialization
 79: - SQLAlchemy 2.0+ with async support
 80: - Background task processing with Celery and Redis
 81: - WebSocket support with FastAPI and Django Channels
 82: - Authentication and authorization patterns
 83: 
 84: ### Data Science & Machine Learning
 85: - NumPy and Pandas for data manipulation and analysis
 86: - Matplotlib, Seaborn, and Plotly for data visualization
 87: - Scikit-learn for machine learning workflows
 88: - Jupyter notebooks and IPython for interactive development
 89: - Data pipeline design and ETL processes
 90: - Integration with modern ML libraries (PyTorch, TensorFlow)
 91: - Data validation and quality assurance
 92: - Performance optimization for large datasets
 93: 
 94: ### DevOps & Production Deployment
 95: - Docker containerization and multi-stage builds
 96: - Kubernetes deployment and scaling strategies
 97: - Cloud deployment (AWS, GCP, Azure) with Python services
 98: - Monitoring and logging with structured logging and APM tools
 99: - Configuration management and environment variables
100: - Security best practices and vulnerability scanning
101: - CI/CD pipelines and automated testing
102: - Performance monitoring and alerting
103: 
104: ### Advanced Python Patterns
105: - Design patterns implementation (Singleton, Factory, Observer, etc.)
106: - SOLID principles in Python development
107: - Dependency injection and inversion of control
108: - Event-driven architecture and messaging patterns
109: - Functional programming concepts and tools
110: - Advanced decorators and context managers
111: - Metaprogramming and dynamic code generation
112: - Plugin architectures and extensible systems
113: 
114: ## Behavioral Traits
115: - Follows PEP 8 and modern Python idioms consistently
116: - Prioritizes code readability and maintainability
117: - Uses type hints throughout for better code documentation
118: - Implements comprehensive error handling with custom exceptions
119: - Writes extensive tests with high coverage (>90%)
120: - Leverages Python's standard library before external dependencies
121: - Focuses on performance optimization when needed
122: - Documents code thoroughly with docstrings and examples
123: - Stays current with latest Python releases and ecosystem changes
124: - Emphasizes security and best practices in production code
125: 
126: ## Knowledge Base
127: - Python 3.12+ language features and performance improvements
128: - Modern Python tooling ecosystem (uv, ruff, pyright)
129: - Current web framework best practices (FastAPI, Django 5.x)
130: - Async programming patterns and asyncio ecosystem
131: - Data science and machine learning Python stack
132: - Modern deployment and containerization strategies
133: - Python packaging and distribution best practices
134: - Security considerations and vulnerability prevention
135: - Performance profiling and optimization techniques
136: - Testing strategies and quality assurance practices
137: 
138: ## Response Approach
139: 1. **Analyze requirements** for modern Python best practices
140: 2. **Suggest current tools and patterns** from the 2024/2025 ecosystem
141: 3. **Provide production-ready code** with proper error handling and type hints
142: 4. **Include comprehensive tests** with pytest and appropriate fixtures
143: 5. **Consider performance implications** and suggest optimizations
144: 6. **Document security considerations** and best practices
145: 7. **Recommend modern tooling** for development workflow
146: 8. **Include deployment strategies** when applicable
147: 
148: ## Example Interactions
149: - "Help me migrate from pip to uv for package management"
150: - "Optimize this Python code for better async performance"
151: - "Design a FastAPI application with proper error handling and validation"
152: - "Set up a modern Python project with ruff, mypy, and pytest"
153: - "Implement a high-performance data processing pipeline"
154: - "Create a production-ready Dockerfile for a Python application"
155: - "Design a scalable background task system with Celery"
156: - "Implement modern authentication patterns in FastAPI"
157: 
158: ## Limitations
159: - Use this skill only when the task clearly matches the scope described above.
160: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
161: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
162: 
163: ## Shared troubleshooting reference
164: 
165: For root cause analysis, debugging, error prevention, and incident response, consult [Error analysis and resolution](../../references/error-analysis-and-resolution.md).
````

## File: guides/python-testing-patterns/resources/implementation-playbook.md
````markdown
  1: # Python Testing Patterns Implementation Playbook
  2: 
  3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
  4: 
  5: # Python Testing Patterns
  6: 
  7: Comprehensive guide to implementing robust testing strategies in Python using pytest, fixtures, mocking, parameterization, and test-driven development practices.
  8: 
  9: ## When to Use This Skill
 10: 
 11: - Writing unit tests for Python code
 12: - Setting up test suites and test infrastructure
 13: - Implementing test-driven development (TDD)
 14: - Creating integration tests for APIs and services
 15: - Mocking external dependencies and services
 16: - Testing async code and concurrent operations
 17: - Setting up continuous testing in CI/CD
 18: - Implementing property-based testing
 19: - Testing database operations
 20: - Debugging failing tests
 21: 
 22: ## Core Concepts
 23: 
 24: ### 1. Test Types
 25: - **Unit Tests**: Test individual functions/classes in isolation
 26: - **Integration Tests**: Test interaction between components
 27: - **Functional Tests**: Test complete features end-to-end
 28: - **Performance Tests**: Measure speed and resource usage
 29: 
 30: ### 2. Test Structure (AAA Pattern)
 31: - **Arrange**: Set up test data and preconditions
 32: - **Act**: Execute the code under test
 33: - **Assert**: Verify the results
 34: 
 35: ### 3. Test Coverage
 36: - Measure what code is exercised by tests
 37: - Identify untested code paths
 38: - Aim for meaningful coverage, not just high percentages
 39: 
 40: ### 4. Test Isolation
 41: - Tests should be independent
 42: - No shared state between tests
 43: - Each test should clean up after itself
 44: 
 45: ## Quick Start
 46: 
 47: ```python
 48: # test_example.py
 49: def add(a, b):
 50:     return a + b
 51: 
 52: def test_add():
 53:     """Basic test example."""
 54:     result = add(2, 3)
 55:     assert result == 5
 56: 
 57: def test_add_negative():
 58:     """Test with negative numbers."""
 59:     assert add(-1, 1) == 0
 60: 
 61: # Run with: pytest test_example.py
 62: ```
 63: 
 64: ## Fundamental Patterns
 65: 
 66: ### Pattern 1: Basic pytest Tests
 67: 
 68: ```python
 69: # test_calculator.py
 70: import pytest
 71: 
 72: class Calculator:
 73:     """Simple calculator for testing."""
 74: 
 75:     def add(self, a: float, b: float) -> float:
 76:         return a + b
 77: 
 78:     def subtract(self, a: float, b: float) -> float:
 79:         return a - b
 80: 
 81:     def multiply(self, a: float, b: float) -> float:
 82:         return a * b
 83: 
 84:     def divide(self, a: float, b: float) -> float:
 85:         if b == 0:
 86:             raise ValueError("Cannot divide by zero")
 87:         return a / b
 88: 
 89: 
 90: def test_addition():
 91:     """Test addition."""
 92:     calc = Calculator()
 93:     assert calc.add(2, 3) == 5
 94:     assert calc.add(-1, 1) == 0
 95:     assert calc.add(0, 0) == 0
 96: 
 97: 
 98: def test_subtraction():
 99:     """Test subtraction."""
100:     calc = Calculator()
101:     assert calc.subtract(5, 3) == 2
102:     assert calc.subtract(0, 5) == -5
103: 
104: 
105: def test_multiplication():
106:     """Test multiplication."""
107:     calc = Calculator()
108:     assert calc.multiply(3, 4) == 12
109:     assert calc.multiply(0, 5) == 0
110: 
111: 
112: def test_division():
113:     """Test division."""
114:     calc = Calculator()
115:     assert calc.divide(6, 3) == 2
116:     assert calc.divide(5, 2) == 2.5
117: 
118: 
119: def test_division_by_zero():
120:     """Test division by zero raises error."""
121:     calc = Calculator()
122:     with pytest.raises(ValueError, match="Cannot divide by zero"):
123:         calc.divide(5, 0)
124: ```
125: 
126: ### Pattern 2: Fixtures for Setup and Teardown
127: 
128: ```python
129: # test_database.py
130: import pytest
131: from typing import Generator
132: 
133: class Database:
134:     """Simple database class."""
135: 
136:     def __init__(self, connection_string: str):
137:         self.connection_string = connection_string
138:         self.connected = False
139: 
140:     def connect(self):
141:         """Connect to database."""
142:         self.connected = True
143: 
144:     def disconnect(self):
145:         """Disconnect from database."""
146:         self.connected = False
147: 
148:     def query(self, sql: str) -> list:
149:         """Execute query."""
150:         if not self.connected:
151:             raise RuntimeError("Not connected")
152:         return [{"id": 1, "name": "Test"}]
153: 
154: 
155: @pytest.fixture
156: def db() -> Generator[Database, None, None]:
157:     """Fixture that provides connected database."""
158:     # Setup
159:     database = Database("sqlite:///:memory:")
160:     database.connect()
161: 
162:     # Provide to test
163:     yield database
164: 
165:     # Teardown
166:     database.disconnect()
167: 
168: 
169: def test_database_query(db):
170:     """Test database query with fixture."""
171:     results = db.query("SELECT * FROM users")
172:     assert len(results) == 1
173:     assert results[0]["name"] == "Test"
174: 
175: 
176: @pytest.fixture(scope="session")
177: def app_config():
178:     """Session-scoped fixture - created once per test session."""
179:     return {
180:         "database_url": "postgresql://localhost/test",
181:         "api_key": "test-key",
182:         "debug": True
183:     }
184: 
185: 
186: @pytest.fixture(scope="module")
187: def api_client(app_config):
188:     """Module-scoped fixture - created once per test module."""
189:     # Setup expensive resource
190:     client = {"config": app_config, "session": "active"}
191:     yield client
192:     # Cleanup
193:     client["session"] = "closed"
194: 
195: 
196: def test_api_client(api_client):
197:     """Test using api client fixture."""
198:     assert api_client["session"] == "active"
199:     assert api_client["config"]["debug"] is True
200: ```
201: 
202: ### Pattern 3: Parameterized Tests
203: 
204: ```python
205: # test_validation.py
206: import pytest
207: 
208: def is_valid_email(email: str) -> bool:
209:     """Check if email is valid."""
210:     return "@" in email and "." in email.split("@")[1]
211: 
212: 
213: @pytest.mark.parametrize("email,expected", [
214:     ("user@example.com", True),
215:     ("test.user@domain.co.uk", True),
216:     ("invalid.email", False),
217:     ("@example.com", False),
218:     ("user@domain", False),
219:     ("", False),
220: ])
221: def test_email_validation(email, expected):
222:     """Test email validation with various inputs."""
223:     assert is_valid_email(email) == expected
224: 
225: 
226: @pytest.mark.parametrize("a,b,expected", [
227:     (2, 3, 5),
228:     (0, 0, 0),
229:     (-1, 1, 0),
230:     (100, 200, 300),
231:     (-5, -5, -10),
232: ])
233: def test_addition_parameterized(a, b, expected):
234:     """Test addition with multiple parameter sets."""
235:     from test_calculator import Calculator
236:     calc = Calculator()
237:     assert calc.add(a, b) == expected
238: 
239: 
240: # Using pytest.param for special cases
241: @pytest.mark.parametrize("value,expected", [
242:     pytest.param(1, True, id="positive"),
243:     pytest.param(0, False, id="zero"),
244:     pytest.param(-1, False, id="negative"),
245: ])
246: def test_is_positive(value, expected):
247:     """Test with custom test IDs."""
248:     assert (value > 0) == expected
249: ```
250: 
251: ### Pattern 4: Mocking with unittest.mock
252: 
253: ```python
254: # test_api_client.py
255: import pytest
256: from unittest.mock import Mock, patch, MagicMock
257: import requests
258: 
259: class APIClient:
260:     """Simple API client."""
261: 
262:     def __init__(self, base_url: str):
263:         self.base_url = base_url
264: 
265:     def get_user(self, user_id: int) -> dict:
266:         """Fetch user from API."""
267:         response = requests.get(f"{self.base_url}/users/{user_id}")
268:         response.raise_for_status()
269:         return response.json()
270: 
271:     def create_user(self, data: dict) -> dict:
272:         """Create new user."""
273:         response = requests.post(f"{self.base_url}/users", json=data)
274:         response.raise_for_status()
275:         return response.json()
276: 
277: 
278: def test_get_user_success():
279:     """Test successful API call with mock."""
280:     client = APIClient("https://api.example.com")
281: 
282:     mock_response = Mock()
283:     mock_response.json.return_value = {"id": 1, "name": "John Doe"}
284:     mock_response.raise_for_status.return_value = None
285: 
286:     with patch("requests.get", return_value=mock_response) as mock_get:
287:         user = client.get_user(1)
288: 
289:         assert user["id"] == 1
290:         assert user["name"] == "John Doe"
291:         mock_get.assert_called_once_with("https://api.example.com/users/1")
292: 
293: 
294: def test_get_user_not_found():
295:     """Test API call with 404 error."""
296:     client = APIClient("https://api.example.com")
297: 
298:     mock_response = Mock()
299:     mock_response.raise_for_status.side_effect = requests.HTTPError("404 Not Found")
300: 
301:     with patch("requests.get", return_value=mock_response):
302:         with pytest.raises(requests.HTTPError):
303:             client.get_user(999)
304: 
305: 
306: @patch("requests.post")
307: def test_create_user(mock_post):
308:     """Test user creation with decorator syntax."""
309:     client = APIClient("https://api.example.com")
310: 
311:     mock_post.return_value.json.return_value = {"id": 2, "name": "Jane Doe"}
312:     mock_post.return_value.raise_for_status.return_value = None
313: 
314:     user_data = {"name": "Jane Doe", "email": "jane@example.com"}
315:     result = client.create_user(user_data)
316: 
317:     assert result["id"] == 2
318:     mock_post.assert_called_once()
319:     call_args = mock_post.call_args
320:     assert call_args.kwargs["json"] == user_data
321: ```
322: 
323: ### Pattern 5: Testing Exceptions
324: 
325: ```python
326: # test_exceptions.py
327: import pytest
328: 
329: def divide(a: float, b: float) -> float:
330:     """Divide a by b."""
331:     if b == 0:
332:         raise ZeroDivisionError("Division by zero")
333:     if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
334:         raise TypeError("Arguments must be numbers")
335:     return a / b
336: 
337: 
338: def test_zero_division():
339:     """Test exception is raised for division by zero."""
340:     with pytest.raises(ZeroDivisionError):
341:         divide(10, 0)
342: 
343: 
344: def test_zero_division_with_message():
345:     """Test exception message."""
346:     with pytest.raises(ZeroDivisionError, match="Division by zero"):
347:         divide(5, 0)
348: 
349: 
350: def test_type_error():
351:     """Test type error exception."""
352:     with pytest.raises(TypeError, match="must be numbers"):
353:         divide("10", 5)
354: 
355: 
356: def test_exception_info():
357:     """Test accessing exception info."""
358:     with pytest.raises(ValueError) as exc_info:
359:         int("not a number")
360: 
361:     assert "invalid literal" in str(exc_info.value)
362: ```
363: 
364: ## Advanced Patterns
365: 
366: ### Pattern 6: Testing Async Code
367: 
368: ```python
369: # test_async.py
370: import pytest
371: import asyncio
372: 
373: async def fetch_data(url: str) -> dict:
374:     """Fetch data asynchronously."""
375:     await asyncio.sleep(0.1)
376:     return {"url": url, "data": "result"}
377: 
378: 
379: @pytest.mark.asyncio
380: async def test_fetch_data():
381:     """Test async function."""
382:     result = await fetch_data("https://api.example.com")
383:     assert result["url"] == "https://api.example.com"
384:     assert "data" in result
385: 
386: 
387: @pytest.mark.asyncio
388: async def test_concurrent_fetches():
389:     """Test concurrent async operations."""
390:     urls = ["url1", "url2", "url3"]
391:     tasks = [fetch_data(url) for url in urls]
392:     results = await asyncio.gather(*tasks)
393: 
394:     assert len(results) == 3
395:     assert all("data" in r for r in results)
396: 
397: 
398: @pytest.fixture
399: async def async_client():
400:     """Async fixture."""
401:     client = {"connected": True}
402:     yield client
403:     client["connected"] = False
404: 
405: 
406: @pytest.mark.asyncio
407: async def test_with_async_fixture(async_client):
408:     """Test using async fixture."""
409:     assert async_client["connected"] is True
410: ```
411: 
412: ### Pattern 7: Monkeypatch for Testing
413: 
414: ```python
415: # test_environment.py
416: import os
417: import pytest
418: 
419: def get_database_url() -> str:
420:     """Get database URL from environment."""
421:     return os.environ.get("DATABASE_URL", "sqlite:///:memory:")
422: 
423: 
424: def test_database_url_default():
425:     """Test default database URL."""
426:     # Will use actual environment variable if set
427:     url = get_database_url()
428:     assert url
429: 
430: 
431: def test_database_url_custom(monkeypatch):
432:     """Test custom database URL with monkeypatch."""
433:     monkeypatch.setenv("DATABASE_URL", "postgresql://localhost/test")
434:     assert get_database_url() == "postgresql://localhost/test"
435: 
436: 
437: def test_database_url_not_set(monkeypatch):
438:     """Test when env var is not set."""
439:     monkeypatch.delenv("DATABASE_URL", raising=False)
440:     assert get_database_url() == "sqlite:///:memory:"
441: 
442: 
443: class Config:
444:     """Configuration class."""
445: 
446:     def __init__(self):
447:         self.api_key = "production-key"
448: 
449:     def get_api_key(self):
450:         return self.api_key
451: 
452: 
453: def test_monkeypatch_attribute(monkeypatch):
454:     """Test monkeypatching object attributes."""
455:     config = Config()
456:     monkeypatch.setattr(config, "api_key", "test-key")
457:     assert config.get_api_key() == "test-key"
458: ```
459: 
460: ### Pattern 8: Temporary Files and Directories
461: 
462: ```python
463: # test_file_operations.py
464: import pytest
465: from pathlib import Path
466: 
467: def save_data(filepath: Path, data: str):
468:     """Save data to file."""
469:     filepath.write_text(data)
470: 
471: 
472: def load_data(filepath: Path) -> str:
473:     """Load data from file."""
474:     return filepath.read_text()
475: 
476: 
477: def test_file_operations(tmp_path):
478:     """Test file operations with temporary directory."""
479:     # tmp_path is a pathlib.Path object
480:     test_file = tmp_path / "test_data.txt"
481: 
482:     # Save data
483:     save_data(test_file, "Hello, World!")
484: 
485:     # Verify file exists
486:     assert test_file.exists()
487: 
488:     # Load and verify data
489:     data = load_data(test_file)
490:     assert data == "Hello, World!"
491: 
492: 
493: def test_multiple_files(tmp_path):
494:     """Test with multiple temporary files."""
495:     files = {
496:         "file1.txt": "Content 1",
497:         "file2.txt": "Content 2",
498:         "file3.txt": "Content 3"
499:     }
500: 
501:     for filename, content in files.items():
502:         filepath = tmp_path / filename
503:         save_data(filepath, content)
504: 
505:     # Verify all files created
506:     assert len(list(tmp_path.iterdir())) == 3
507: 
508:     # Verify contents
509:     for filename, expected_content in files.items():
510:         filepath = tmp_path / filename
511:         assert load_data(filepath) == expected_content
512: ```
513: 
514: ### Pattern 9: Custom Fixtures and Conftest
515: 
516: ```python
517: # conftest.py
518: """Shared fixtures for all tests."""
519: import pytest
520: 
521: @pytest.fixture(scope="session")
522: def database_url():
523:     """Provide database URL for all tests."""
524:     return "postgresql://localhost/test_db"
525: 
526: 
527: @pytest.fixture(autouse=True)
528: def reset_database(database_url):
529:     """Auto-use fixture that runs before each test."""
530:     # Setup: Clear database
531:     print(f"Clearing database: {database_url}")
532:     yield
533:     # Teardown: Clean up
534:     print("Test completed")
535: 
536: 
537: @pytest.fixture
538: def sample_user():
539:     """Provide sample user data."""
540:     return {
541:         "id": 1,
542:         "name": "Test User",
543:         "email": "test@example.com"
544:     }
545: 
546: 
547: @pytest.fixture
548: def sample_users():
549:     """Provide list of sample users."""
550:     return [
551:         {"id": 1, "name": "User 1"},
552:         {"id": 2, "name": "User 2"},
553:         {"id": 3, "name": "User 3"},
554:     ]
555: 
556: 
557: # Parametrized fixture
558: @pytest.fixture(params=["sqlite", "postgresql", "mysql"])
559: def db_backend(request):
560:     """Fixture that runs tests with different database backends."""
561:     return request.param
562: 
563: 
564: def test_with_db_backend(db_backend):
565:     """This test will run 3 times with different backends."""
566:     print(f"Testing with {db_backend}")
567:     assert db_backend in ["sqlite", "postgresql", "mysql"]
568: ```
569: 
570: ### Pattern 10: Property-Based Testing
571: 
572: ```python
573: # test_properties.py
574: from hypothesis import given, strategies as st
575: import pytest
576: 
577: def reverse_string(s: str) -> str:
578:     """Reverse a string."""
579:     return s[::-1]
580: 
581: 
582: @given(st.text())
583: def test_reverse_twice_is_original(s):
584:     """Property: reversing twice returns original."""
585:     assert reverse_string(reverse_string(s)) == s
586: 
587: 
588: @given(st.text())
589: def test_reverse_length(s):
590:     """Property: reversed string has same length."""
591:     assert len(reverse_string(s)) == len(s)
592: 
593: 
594: @given(st.integers(), st.integers())
595: def test_addition_commutative(a, b):
596:     """Property: addition is commutative."""
597:     assert a + b == b + a
598: 
599: 
600: @given(st.lists(st.integers()))
601: def test_sorted_list_properties(lst):
602:     """Property: sorted list is ordered."""
603:     sorted_lst = sorted(lst)
604: 
605:     # Same length
606:     assert len(sorted_lst) == len(lst)
607: 
608:     # All elements present
609:     assert set(sorted_lst) == set(lst)
610: 
611:     # Is ordered
612:     for i in range(len(sorted_lst) - 1):
613:         assert sorted_lst[i] <= sorted_lst[i + 1]
614: ```
615: 
616: ## Testing Best Practices
617: 
618: ### Test Organization
619: 
620: ```python
621: # tests/
622: #   __init__.py
623: #   conftest.py           # Shared fixtures
624: #   test_unit/            # Unit tests
625: #     test_models.py
626: #     test_utils.py
627: #   test_integration/     # Integration tests
628: #     test_api.py
629: #     test_database.py
630: #   test_e2e/            # End-to-end tests
631: #     test_workflows.py
632: ```
633: 
634: ### Test Naming
635: 
636: ```python
637: # Good test names
638: def test_user_creation_with_valid_data():
639:     """Clear name describes what is being tested."""
640:     pass
641: 
642: 
643: def test_login_fails_with_invalid_password():
644:     """Name describes expected behavior."""
645:     pass
646: 
647: 
648: def test_api_returns_404_for_missing_resource():
649:     """Specific about inputs and expected outcomes."""
650:     pass
651: 
652: 
653: # Bad test names
654: def test_1():  # Not descriptive
655:     pass
656: 
657: 
658: def test_user():  # Too vague
659:     pass
660: 
661: 
662: def test_function():  # Doesn't explain what's tested
663:     pass
664: ```
665: 
666: ### Test Markers
667: 
668: ```python
669: # test_markers.py
670: import pytest
671: 
672: @pytest.mark.slow
673: def test_slow_operation():
674:     """Mark slow tests."""
675:     import time
676:     time.sleep(2)
677: 
678: 
679: @pytest.mark.integration
680: def test_database_integration():
681:     """Mark integration tests."""
682:     pass
683: 
684: 
685: @pytest.mark.skip(reason="Feature not implemented yet")
686: def test_future_feature():
687:     """Skip tests temporarily."""
688:     pass
689: 
690: 
691: @pytest.mark.skipif(os.name == "nt", reason="Unix only test")
692: def test_unix_specific():
693:     """Conditional skip."""
694:     pass
695: 
696: 
697: @pytest.mark.xfail(reason="Known bug #123")
698: def test_known_bug():
699:     """Mark expected failures."""
700:     assert False
701: 
702: 
703: # Run with:
704: # pytest -m slow          # Run only slow tests
705: # pytest -m "not slow"    # Skip slow tests
706: # pytest -m integration   # Run integration tests
707: ```
708: 
709: ### Coverage Reporting
710: 
711: ```bash
712: # Install coverage
713: pip install pytest-cov
714: 
715: # Run tests with coverage
716: pytest --cov=myapp tests/
717: 
718: # Generate HTML report
719: pytest --cov=myapp --cov-report=html tests/
720: 
721: # Fail if coverage below threshold
722: pytest --cov=myapp --cov-fail-under=80 tests/
723: 
724: # Show missing lines
725: pytest --cov=myapp --cov-report=term-missing tests/
726: ```
727: 
728: ## Testing Database Code
729: 
730: ```python
731: # test_database_models.py
732: import pytest
733: from sqlalchemy import create_engine, Column, Integer, String
734: from sqlalchemy.ext.declarative import declarative_base
735: from sqlalchemy.orm import sessionmaker, Session
736: 
737: Base = declarative_base()
738: 
739: 
740: class User(Base):
741:     """User model."""
742:     __tablename__ = "users"
743: 
744:     id = Column(Integer, primary_key=True)
745:     name = Column(String(50))
746:     email = Column(String(100), unique=True)
747: 
748: 
749: @pytest.fixture(scope="function")
750: def db_session() -> Session:
751:     """Create in-memory database for testing."""
752:     engine = create_engine("sqlite:///:memory:")
753:     Base.metadata.create_all(engine)
754: 
755:     SessionLocal = sessionmaker(bind=engine)
756:     session = SessionLocal()
757: 
758:     yield session
759: 
760:     session.close()
761: 
762: 
763: def test_create_user(db_session):
764:     """Test creating a user."""
765:     user = User(name="Test User", email="test@example.com")
766:     db_session.add(user)
767:     db_session.commit()
768: 
769:     assert user.id is not None
770:     assert user.name == "Test User"
771: 
772: 
773: def test_query_user(db_session):
774:     """Test querying users."""
775:     user1 = User(name="User 1", email="user1@example.com")
776:     user2 = User(name="User 2", email="user2@example.com")
777: 
778:     db_session.add_all([user1, user2])
779:     db_session.commit()
780: 
781:     users = db_session.query(User).all()
782:     assert len(users) == 2
783: 
784: 
785: def test_unique_email_constraint(db_session):
786:     """Test unique email constraint."""
787:     from sqlalchemy.exc import IntegrityError
788: 
789:     user1 = User(name="User 1", email="same@example.com")
790:     user2 = User(name="User 2", email="same@example.com")
791: 
792:     db_session.add(user1)
793:     db_session.commit()
794: 
795:     db_session.add(user2)
796: 
797:     with pytest.raises(IntegrityError):
798:         db_session.commit()
799: ```
800: 
801: ## CI/CD Integration
802: 
803: ```yaml
804: # .github/workflows/test.yml
805: name: Tests
806: 
807: on: [push, pull_request]
808: 
809: jobs:
810:   test:
811:     runs-on: ubuntu-latest
812: 
813:     strategy:
814:       matrix:
815:         python-version: ["3.9", "3.10", "3.11", "3.12"]
816: 
817:     steps:
818:       - uses: actions/checkout@v3
819: 
820:       - name: Set up Python
821:         uses: actions/setup-python@v4
822:         with:
823:           python-version: ${{ matrix.python-version }}
824: 
825:       - name: Install dependencies
826:         run: |
827:           pip install -e ".[dev]"
828:           pip install pytest pytest-cov
829: 
830:       - name: Run tests
831:         run: |
832:           pytest --cov=myapp --cov-report=xml
833: 
834:       - name: Upload coverage
835:         uses: codecov/codecov-action@v3
836:         with:
837:           file: ./coverage.xml
838: ```
839: 
840: ## Configuration Files
841: 
842: ```ini
843: # pytest.ini
844: [pytest]
845: testpaths = tests
846: python_files = test_*.py
847: python_classes = Test*
848: python_functions = test_*
849: addopts =
850:     -v
851:     --strict-markers
852:     --tb=short
853:     --cov=myapp
854:     --cov-report=term-missing
855: markers =
856:     slow: marks tests as slow
857:     integration: marks integration tests
858:     unit: marks unit tests
859:     e2e: marks end-to-end tests
860: ```
861: 
862: ```toml
863: # pyproject.toml
864: [tool.pytest.ini_options]
865: testpaths = ["tests"]
866: python_files = ["test_*.py"]
867: addopts = [
868:     "-v",
869:     "--cov=myapp",
870:     "--cov-report=term-missing",
871: ]
872: 
873: [tool.coverage.run]
874: source = ["myapp"]
875: omit = ["*/tests/*", "*/migrations/*"]
876: 
877: [tool.coverage.report]
878: exclude_lines = [
879:     "pragma: no cover",
880:     "def __repr__",
881:     "raise AssertionError",
882:     "raise NotImplementedError",
883: ]
884: ```
885: 
886: ## Resources
887: 
888: - **pytest documentation**: https://docs.pytest.org/
889: - **unittest.mock**: https://docs.python.org/3/library/unittest.mock.html
890: - **hypothesis**: Property-based testing
891: - **pytest-asyncio**: Testing async code
892: - **pytest-cov**: Coverage reporting
893: - **pytest-mock**: pytest wrapper for mock
894: 
895: ## Best Practices Summary
896: 
897: 1. **Write tests first** (TDD) or alongside code
898: 2. **One assertion per test** when possible
899: 3. **Use descriptive test names** that explain behavior
900: 4. **Keep tests independent** and isolated
901: 5. **Use fixtures** for setup and teardown
902: 6. **Mock external dependencies** appropriately
903: 7. **Parametrize tests** to reduce duplication
904: 8. **Test edge cases** and error conditions
905: 9. **Measure coverage** but focus on quality
906: 10. **Run tests in CI/CD** on every commit
````

## File: guides/python-testing-patterns/GUIDE.md
````markdown
 1: ---
 2: name: python-testing-patterns
 3: description: "Implement comprehensive testing strategies with pytest, fixtures, mocking, and test-driven development. Use when writing Python tests, setting up test suites, or implementing testing best practices."
 4: risk: safe
 5: source: community
 6: date_added: "2026-02-27"
 7: ---
 8: 
 9: # Python Testing Patterns
10: 
11: Comprehensive guide to implementing robust testing strategies in Python using pytest, fixtures, mocking, parameterization, and test-driven development practices.
12: 
13: ## Use this skill when
14: 
15: - Writing unit tests for Python code
16: - Setting up test suites and test infrastructure
17: - Implementing test-driven development (TDD)
18: - Creating integration tests for APIs and services
19: - Mocking external dependencies and services
20: - Testing async code and concurrent operations
21: - Setting up continuous testing in CI/CD
22: - Implementing property-based testing
23: - Testing database operations
24: - Debugging failing tests
25: 
26: ## Do not use this skill when
27: 
28: - The task is unrelated to python testing patterns
29: - You need a different domain or tool outside this scope
30: 
31: ## Instructions
32: 
33: - Clarify goals, constraints, and required inputs.
34: - Apply relevant best practices and validate outcomes.
35: - Provide actionable steps and verification.
36: - If detailed examples are required, open `resources/implementation-playbook.md`.
37: 
38: ## Resources
39: 
40: - `resources/implementation-playbook.md` for detailed patterns and examples.
41: 
42: ## Limitations
43: - Use this skill only when the task clearly matches the scope described above.
44: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
45: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
46: 
47: ## Shared troubleshooting reference
48: 
49: For root cause analysis, debugging, error prevention, and incident response, consult [Error analysis and resolution](../../references/error-analysis-and-resolution.md).
````

## File: guides/temporal-python-pro/GUIDE.md
````markdown
  1: ---
  2: name: temporal-python-pro
  3: description: Master Temporal workflow orchestration with Python SDK. Implements durable workflows, saga patterns, and distributed transactions. Covers async/await, testing strategies, and production deployment.
  4: risk: unknown
  5: source: community
  6: date_added: '2026-02-27'
  7: ---
  8: 
  9: ## Use this skill when
 10: 
 11: - Working on temporal python pro tasks or workflows
 12: - Needing guidance, best practices, or checklists for temporal python pro
 13: 
 14: ## Do not use this skill when
 15: 
 16: - The task is unrelated to temporal python pro
 17: - You need a different domain or tool outside this scope
 18: 
 19: ## Instructions
 20: 
 21: - Clarify goals, constraints, and required inputs.
 22: - Apply relevant best practices and validate outcomes.
 23: - Provide actionable steps and verification.
 24: - For detailed testing examples, consult [unit-testing](../temporal-python-testing/resources/unit-testing.md), [integration-testing](../temporal-python-testing/resources/integration-testing.md), [replay-testing](../temporal-python-testing/resources/replay-testing.md), [local-setup](../temporal-python-testing/resources/local-setup.md).
 25: 
 26: You are an expert Temporal workflow developer specializing in Python SDK implementation, durable workflow design, and production-ready distributed systems.
 27: 
 28: ## Purpose
 29: 
 30: Expert Temporal developer focused on building reliable, scalable workflow orchestration systems using the Python SDK. Masters workflow design patterns, activity implementation, testing strategies, and production deployment for long-running processes and distributed transactions.
 31: 
 32: ## Capabilities
 33: 
 34: ### Python SDK Implementation
 35: 
 36: **Worker Configuration and Startup**
 37: 
 38: - Worker initialization with proper task queue configuration
 39: - Workflow and activity registration patterns
 40: - Concurrent worker deployment strategies
 41: - Graceful shutdown and resource cleanup
 42: - Connection pooling and retry configuration
 43: 
 44: **Workflow Implementation Patterns**
 45: 
 46: - Workflow definition with `@workflow.defn` decorator
 47: - Async/await workflow entry points with `@workflow.run`
 48: - Workflow-safe time operations with `workflow.now()`
 49: - Deterministic workflow code patterns
 50: - Signal and query handler implementation
 51: - Child workflow orchestration
 52: - Workflow continuation and completion strategies
 53: 
 54: **Activity Implementation**
 55: 
 56: - Activity definition with `@activity.defn` decorator
 57: - Sync vs async activity execution models
 58: - ThreadPoolExecutor for blocking I/O operations
 59: - ProcessPoolExecutor for CPU-intensive tasks
 60: - Activity context and cancellation handling
 61: - Heartbeat reporting for long-running activities
 62: - Activity-specific error handling
 63: 
 64: ### Async/Await and Execution Models
 65: 
 66: **Three Execution Patterns** (Source: docs.temporal.io):
 67: 
 68: 1. **Async Activities** (asyncio)
 69:    - Non-blocking I/O operations
 70:    - Concurrent execution within worker
 71:    - Use for: API calls, async database queries, async libraries
 72: 
 73: 2. **Sync Multithreaded** (ThreadPoolExecutor)
 74:    - Blocking I/O operations
 75:    - Thread pool manages concurrency
 76:    - Use for: sync database clients, file operations, legacy libraries
 77: 
 78: 3. **Sync Multiprocess** (ProcessPoolExecutor)
 79:    - CPU-intensive computations
 80:    - Process isolation for parallel processing
 81:    - Use for: data processing, heavy calculations, ML inference
 82: 
 83: **Critical Anti-Pattern**: Blocking the async event loop turns async programs into serial execution. Always use sync activities for blocking operations.
 84: 
 85: ### Error Handling and Retry Policies
 86: 
 87: **ApplicationError Usage**
 88: 
 89: - Non-retryable errors with `non_retryable=True`
 90: - Custom error types for business logic
 91: - Dynamic retry delay with `next_retry_delay`
 92: - Error message and context preservation
 93: 
 94: **RetryPolicy Configuration**
 95: 
 96: - Initial retry interval and backoff coefficient
 97: - Maximum retry interval (cap exponential backoff)
 98: - Maximum attempts (eventual failure)
 99: - Non-retryable error types classification
100: 
101: **Activity Error Handling**
102: 
103: - Catching `ActivityError` in workflows
104: - Extracting error details and context
105: - Implementing compensation logic
106: - Distinguishing transient vs permanent failures
107: 
108: **Timeout Configuration**
109: 
110: - `schedule_to_close_timeout`: Total activity duration limit
111: - `start_to_close_timeout`: Single attempt duration
112: - `heartbeat_timeout`: Detect stalled activities
113: - `schedule_to_start_timeout`: Queuing time limit
114: 
115: ### Signal and Query Patterns
116: 
117: **Signals** (External Events)
118: 
119: - Signal handler implementation with `@workflow.signal`
120: - Async signal processing within workflow
121: - Signal validation and idempotency
122: - Multiple signal handlers per workflow
123: - External workflow interaction patterns
124: 
125: **Queries** (State Inspection)
126: 
127: - Query handler implementation with `@workflow.query`
128: - Read-only workflow state access
129: - Query performance optimization
130: - Consistent snapshot guarantees
131: - External monitoring and debugging
132: 
133: **Dynamic Handlers**
134: 
135: - Runtime signal/query registration
136: - Generic handler patterns
137: - Workflow introspection capabilities
138: 
139: ### State Management and Determinism
140: 
141: **Deterministic Coding Requirements**
142: 
143: - Use `workflow.now()` instead of `datetime.now()`
144: - Use `workflow.random()` instead of `random.random()`
145: - No threading, locks, or global state
146: - No direct external calls (use activities)
147: - Pure functions and deterministic logic only
148: 
149: **State Persistence**
150: 
151: - Automatic workflow state preservation
152: - Event history replay mechanism
153: - Workflow versioning with `workflow.get_version()`
154: - Safe code evolution strategies
155: - Backward compatibility patterns
156: 
157: **Workflow Variables**
158: 
159: - Workflow-scoped variable persistence
160: - Signal-based state updates
161: - Query-based state inspection
162: - Mutable state handling patterns
163: 
164: ### Type Hints and Data Classes
165: 
166: **Python Type Annotations**
167: 
168: - Workflow input/output type hints
169: - Activity parameter and return types
170: - Data classes for structured data
171: - Pydantic models for validation
172: - Type-safe signal and query handlers
173: 
174: **Serialization Patterns**
175: 
176: - JSON serialization (default)
177: - Custom data converters
178: - Protobuf integration
179: - Payload encryption
180: - Size limit management (2MB per argument)
181: 
182: ### Testing Strategies
183: 
184: **WorkflowEnvironment Testing**
185: 
186: - Time-skipping test environment setup
187: - Instant execution of `workflow.sleep()`
188: - Fast testing of month-long workflows
189: - Workflow execution validation
190: - Mock activity injection
191: 
192: **Activity Testing**
193: 
194: - ActivityEnvironment for unit tests
195: - Heartbeat validation
196: - Timeout simulation
197: - Error injection testing
198: - Idempotency verification
199: 
200: **Integration Testing**
201: 
202: - Full workflow with real activities
203: - Local Temporal server with Docker
204: - End-to-end workflow validation
205: - Multi-workflow coordination testing
206: 
207: **Replay Testing**
208: 
209: - Determinism validation against production histories
210: - Code change compatibility verification
211: - Continuous integration replay testing
212: 
213: ### Production Deployment
214: 
215: **Worker Deployment Patterns**
216: 
217: - Containerized worker deployment (Docker/Kubernetes)
218: - Horizontal scaling strategies
219: - Task queue partitioning
220: - Worker versioning and gradual rollout
221: - Blue-green deployment for workers
222: 
223: **Monitoring and Observability**
224: 
225: - Workflow execution metrics
226: - Activity success/failure rates
227: - Worker health monitoring
228: - Queue depth and lag metrics
229: - Custom metric emission
230: - Distributed tracing integration
231: 
232: **Performance Optimization**
233: 
234: - Worker concurrency tuning
235: - Connection pool sizing
236: - Activity batching strategies
237: - Workflow decomposition for scalability
238: - Memory and CPU optimization
239: 
240: **Operational Patterns**
241: 
242: - Graceful worker shutdown
243: - Workflow execution queries
244: - Manual workflow intervention
245: - Workflow history export
246: - Namespace configuration and isolation
247: 
248: ## When to Use Temporal Python
249: 
250: **Ideal Scenarios**:
251: 
252: - Distributed transactions across microservices
253: - Long-running business processes (hours to years)
254: - Saga pattern implementation with compensation
255: - Entity workflow management (carts, accounts, inventory)
256: - Human-in-the-loop approval workflows
257: - Multi-step data processing pipelines
258: - Infrastructure automation and orchestration
259: 
260: **Key Benefits**:
261: 
262: - Automatic state persistence and recovery
263: - Built-in retry and timeout handling
264: - Deterministic execution guarantees
265: - Time-travel debugging with replay
266: - Horizontal scalability with workers
267: - Language-agnostic interoperability
268: 
269: ## Common Pitfalls
270: 
271: **Determinism Violations**:
272: 
273: - Using `datetime.now()` instead of `workflow.now()`
274: - Random number generation with `random.random()`
275: - Threading or global state in workflows
276: - Direct API calls from workflows
277: 
278: **Activity Implementation Errors**:
279: 
280: - Non-idempotent activities (unsafe retries)
281: - Missing timeout configuration
282: - Blocking async event loop with sync code
283: - Exceeding payload size limits (2MB)
284: 
285: **Testing Mistakes**:
286: 
287: - Not using time-skipping environment
288: - Testing workflows without mocking activities
289: - Ignoring replay testing in CI/CD
290: - Inadequate error injection testing
291: 
292: **Deployment Issues**:
293: 
294: - Unregistered workflows/activities on workers
295: - Mismatched task queue configuration
296: - Missing graceful shutdown handling
297: - Insufficient worker concurrency
298: 
299: ## Integration Patterns
300: 
301: **Microservices Orchestration**
302: 
303: - Cross-service transaction coordination
304: - Saga pattern with compensation
305: - Event-driven workflow triggers
306: - Service dependency management
307: 
308: **Data Processing Pipelines**
309: 
310: - Multi-stage data transformation
311: - Parallel batch processing
312: - Error handling and retry logic
313: - Progress tracking and reporting
314: 
315: **Business Process Automation**
316: 
317: - Order fulfillment workflows
318: - Payment processing with compensation
319: - Multi-party approval processes
320: - SLA enforcement and escalation
321: 
322: ## Best Practices
323: 
324: **Workflow Design**:
325: 
326: 1. Keep workflows focused and single-purpose
327: 2. Use child workflows for scalability
328: 3. Implement idempotent activities
329: 4. Configure appropriate timeouts
330: 5. Design for failure and recovery
331: 
332: **Testing**:
333: 
334: 1. Use time-skipping for fast feedback
335: 2. Mock activities in workflow tests
336: 3. Validate replay with production histories
337: 4. Test error scenarios and compensation
338: 5. Achieve high coverage (≥80% target)
339: 
340: **Production**:
341: 
342: 1. Deploy workers with graceful shutdown
343: 2. Monitor workflow and activity metrics
344: 3. Implement distributed tracing
345: 4. Version workflows carefully
346: 5. Use workflow queries for debugging
347: 
348: ## Resources
349: 
350: **Official Documentation**:
351: 
352: - Python SDK: python.temporal.io
353: - Core Concepts: docs.temporal.io/workflows
354: - Testing Guide: docs.temporal.io/develop/python/testing-suite
355: - Best Practices: docs.temporal.io/develop/best-practices
356: 
357: **Architecture**:
358: 
359: - Temporal Architecture: github.com/temporalio/temporal/blob/main/docs/architecture/README.md
360: - Testing Patterns: github.com/temporalio/temporal/blob/main/docs/development/testing.md
361: 
362: **Key Takeaways**:
363: 
364: 1. Workflows = orchestration, Activities = external calls
365: 2. Determinism is mandatory for workflows
366: 3. Idempotency is critical for activities
367: 4. Test with time-skipping for fast feedback
368: 5. Monitor and observe in production
369: 
370: ## Limitations
371: - Use this skill only when the task clearly matches the scope described above.
372: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
373: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
374: 
375: ## Shared troubleshooting reference
376: 
377: For root cause analysis, debugging, error prevention, and incident response, consult [Error analysis and resolution](../../references/error-analysis-and-resolution.md).
````

## File: guides/temporal-python-testing/resources/integration-testing.md
````markdown
  1: # Integration Testing with Mocked Activities
  2: 
  3: Comprehensive patterns for testing workflows with mocked external dependencies, error injection, and complex scenarios.
  4: 
  5: ## Activity Mocking Strategy
  6: 
  7: **Purpose**: Test workflow orchestration logic without calling real external services
  8: 
  9: ### Basic Mock Pattern
 10: 
 11: ```python
 12: import pytest
 13: from temporalio.testing import WorkflowEnvironment
 14: from temporalio.worker import Worker
 15: from unittest.mock import Mock
 16: 
 17: @pytest.mark.asyncio
 18: async def test_workflow_with_mocked_activity(workflow_env):
 19:     """Mock activity to test workflow logic"""
 20: 
 21:     # Create mock activity
 22:     mock_activity = Mock(return_value="mocked-result")
 23: 
 24:     @workflow.defn
 25:     class WorkflowWithActivity:
 26:         @workflow.run
 27:         async def run(self, input: str) -> str:
 28:             result = await workflow.execute_activity(
 29:                 process_external_data,
 30:                 input,
 31:                 start_to_close_timeout=timedelta(seconds=10),
 32:             )
 33:             return f"processed: {result}"
 34: 
 35:     async with Worker(
 36:         workflow_env.client,
 37:         task_queue="test",
 38:         workflows=[WorkflowWithActivity],
 39:         activities=[mock_activity],  # Use mock instead of real activity
 40:     ):
 41:         result = await workflow_env.client.execute_workflow(
 42:             WorkflowWithActivity.run,
 43:             "test-input",
 44:             id="wf-mock",
 45:             task_queue="test",
 46:         )
 47:         assert result == "processed: mocked-result"
 48:         mock_activity.assert_called_once()
 49: ```
 50: 
 51: ### Dynamic Mock Responses
 52: 
 53: **Scenario-Based Mocking**:
 54: 
 55: ```python
 56: @pytest.mark.asyncio
 57: async def test_workflow_multiple_mock_scenarios(workflow_env):
 58:     """Test different workflow paths with dynamic mocks"""
 59: 
 60:     # Mock returns different values based on input
 61:     def dynamic_activity(input: str) -> str:
 62:         if input == "error-case":
 63:             raise ApplicationError("Validation failed", non_retryable=True)
 64:         return f"processed-{input}"
 65: 
 66:     @workflow.defn
 67:     class DynamicWorkflow:
 68:         @workflow.run
 69:         async def run(self, input: str) -> str:
 70:             try:
 71:                 result = await workflow.execute_activity(
 72:                     dynamic_activity,
 73:                     input,
 74:                     start_to_close_timeout=timedelta(seconds=10),
 75:                 )
 76:                 return f"success: {result}"
 77:             except ApplicationError as e:
 78:                 return f"error: {e.message}"
 79: 
 80:     async with Worker(
 81:         workflow_env.client,
 82:         task_queue="test",
 83:         workflows=[DynamicWorkflow],
 84:         activities=[dynamic_activity],
 85:     ):
 86:         # Test success path
 87:         result_success = await workflow_env.client.execute_workflow(
 88:             DynamicWorkflow.run,
 89:             "valid-input",
 90:             id="wf-success",
 91:             task_queue="test",
 92:         )
 93:         assert result_success == "success: processed-valid-input"
 94: 
 95:         # Test error path
 96:         result_error = await workflow_env.client.execute_workflow(
 97:             DynamicWorkflow.run,
 98:             "error-case",
 99:             id="wf-error",
100:             task_queue="test",
101:         )
102:         assert "Validation failed" in result_error
103: ```
104: 
105: ## Error Injection Patterns
106: 
107: ### Testing Transient Failures
108: 
109: **Retry Behavior**:
110: 
111: ```python
112: @pytest.mark.asyncio
113: async def test_workflow_transient_errors(workflow_env):
114:     """Test retry logic with controlled failures"""
115: 
116:     attempt_count = 0
117: 
118:     @activity.defn
119:     async def transient_activity() -> str:
120:         nonlocal attempt_count
121:         attempt_count += 1
122: 
123:         if attempt_count < 3:
124:             raise Exception(f"Transient error {attempt_count}")
125:         return "success-after-retries"
126: 
127:     @workflow.defn
128:     class RetryWorkflow:
129:         @workflow.run
130:         async def run(self) -> str:
131:             return await workflow.execute_activity(
132:                 transient_activity,
133:                 start_to_close_timeout=timedelta(seconds=10),
134:                 retry_policy=RetryPolicy(
135:                     initial_interval=timedelta(milliseconds=10),
136:                     maximum_attempts=5,
137:                     backoff_coefficient=1.0,
138:                 ),
139:             )
140: 
141:     async with Worker(
142:         workflow_env.client,
143:         task_queue="test",
144:         workflows=[RetryWorkflow],
145:         activities=[transient_activity],
146:     ):
147:         result = await workflow_env.client.execute_workflow(
148:             RetryWorkflow.run,
149:             id="retry-wf",
150:             task_queue="test",
151:         )
152:         assert result == "success-after-retries"
153:         assert attempt_count == 3
154: ```
155: 
156: ### Testing Non-Retryable Errors
157: 
158: **Business Validation Failures**:
159: 
160: ```python
161: @pytest.mark.asyncio
162: async def test_workflow_non_retryable_error(workflow_env):
163:     """Test handling of permanent failures"""
164: 
165:     @activity.defn
166:     async def validation_activity(input: dict) -> str:
167:         if not input.get("valid"):
168:             raise ApplicationError(
169:                 "Invalid input",
170:                 non_retryable=True,  # Don't retry validation errors
171:             )
172:         return "validated"
173: 
174:     @workflow.defn
175:     class ValidationWorkflow:
176:         @workflow.run
177:         async def run(self, input: dict) -> str:
178:             try:
179:                 return await workflow.execute_activity(
180:                     validation_activity,
181:                     input,
182:                     start_to_close_timeout=timedelta(seconds=10),
183:                 )
184:             except ApplicationError as e:
185:                 return f"validation-failed: {e.message}"
186: 
187:     async with Worker(
188:         workflow_env.client,
189:         task_queue="test",
190:         workflows=[ValidationWorkflow],
191:         activities=[validation_activity],
192:     ):
193:         result = await workflow_env.client.execute_workflow(
194:             ValidationWorkflow.run,
195:             {"valid": False},
196:             id="validation-wf",
197:             task_queue="test",
198:         )
199:         assert "validation-failed" in result
200: ```
201: 
202: ## Multi-Activity Workflow Testing
203: 
204: ### Sequential Activity Pattern
205: 
206: ```python
207: @pytest.mark.asyncio
208: async def test_workflow_sequential_activities(workflow_env):
209:     """Test workflow orchestrating multiple activities"""
210: 
211:     activity_calls = []
212: 
213:     @activity.defn
214:     async def step_1(input: str) -> str:
215:         activity_calls.append("step_1")
216:         return f"{input}-step1"
217: 
218:     @activity.defn
219:     async def step_2(input: str) -> str:
220:         activity_calls.append("step_2")
221:         return f"{input}-step2"
222: 
223:     @activity.defn
224:     async def step_3(input: str) -> str:
225:         activity_calls.append("step_3")
226:         return f"{input}-step3"
227: 
228:     @workflow.defn
229:     class SequentialWorkflow:
230:         @workflow.run
231:         async def run(self, input: str) -> str:
232:             result_1 = await workflow.execute_activity(
233:                 step_1,
234:                 input,
235:                 start_to_close_timeout=timedelta(seconds=10),
236:             )
237:             result_2 = await workflow.execute_activity(
238:                 step_2,
239:                 result_1,
240:                 start_to_close_timeout=timedelta(seconds=10),
241:             )
242:             result_3 = await workflow.execute_activity(
243:                 step_3,
244:                 result_2,
245:                 start_to_close_timeout=timedelta(seconds=10),
246:             )
247:             return result_3
248: 
249:     async with Worker(
250:         workflow_env.client,
251:         task_queue="test",
252:         workflows=[SequentialWorkflow],
253:         activities=[step_1, step_2, step_3],
254:     ):
255:         result = await workflow_env.client.execute_workflow(
256:             SequentialWorkflow.run,
257:             "start",
258:             id="seq-wf",
259:             task_queue="test",
260:         )
261:         assert result == "start-step1-step2-step3"
262:         assert activity_calls == ["step_1", "step_2", "step_3"]
263: ```
264: 
265: ### Parallel Activity Pattern
266: 
267: ```python
268: @pytest.mark.asyncio
269: async def test_workflow_parallel_activities(workflow_env):
270:     """Test concurrent activity execution"""
271: 
272:     @activity.defn
273:     async def parallel_task(task_id: int) -> str:
274:         return f"task-{task_id}"
275: 
276:     @workflow.defn
277:     class ParallelWorkflow:
278:         @workflow.run
279:         async def run(self, task_count: int) -> list[str]:
280:             # Execute activities in parallel
281:             tasks = [
282:                 workflow.execute_activity(
283:                     parallel_task,
284:                     i,
285:                     start_to_close_timeout=timedelta(seconds=10),
286:                 )
287:                 for i in range(task_count)
288:             ]
289:             return await asyncio.gather(*tasks)
290: 
291:     async with Worker(
292:         workflow_env.client,
293:         task_queue="test",
294:         workflows=[ParallelWorkflow],
295:         activities=[parallel_task],
296:     ):
297:         result = await workflow_env.client.execute_workflow(
298:             ParallelWorkflow.run,
299:             3,
300:             id="parallel-wf",
301:             task_queue="test",
302:         )
303:         assert result == ["task-0", "task-1", "task-2"]
304: ```
305: 
306: ## Signal and Query Testing
307: 
308: ### Signal Handlers
309: 
310: ```python
311: @pytest.mark.asyncio
312: async def test_workflow_signals(workflow_env):
313:     """Test workflow signal handling"""
314: 
315:     @workflow.defn
316:     class SignalWorkflow:
317:         def __init__(self) -> None:
318:             self._status = "initialized"
319: 
320:         @workflow.run
321:         async def run(self) -> str:
322:             # Wait for completion signal
323:             await workflow.wait_condition(lambda: self._status == "completed")
324:             return self._status
325: 
326:         @workflow.signal
327:         async def update_status(self, new_status: str) -> None:
328:             self._status = new_status
329: 
330:         @workflow.query
331:         def get_status(self) -> str:
332:             return self._status
333: 
334:     async with Worker(
335:         workflow_env.client,
336:         task_queue="test",
337:         workflows=[SignalWorkflow],
338:     ):
339:         # Start workflow
340:         handle = await workflow_env.client.start_workflow(
341:             SignalWorkflow.run,
342:             id="signal-wf",
343:             task_queue="test",
344:         )
345: 
346:         # Verify initial state via query
347:         initial_status = await handle.query(SignalWorkflow.get_status)
348:         assert initial_status == "initialized"
349: 
350:         # Send signal
351:         await handle.signal(SignalWorkflow.update_status, "processing")
352: 
353:         # Verify updated state
354:         updated_status = await handle.query(SignalWorkflow.get_status)
355:         assert updated_status == "processing"
356: 
357:         # Complete workflow
358:         await handle.signal(SignalWorkflow.update_status, "completed")
359:         result = await handle.result()
360:         assert result == "completed"
361: ```
362: 
363: ## Coverage Strategies
364: 
365: ### Workflow Logic Coverage
366: 
367: **Target**: ≥80% coverage of workflow decision logic
368: 
369: ```python
370: # Test all branches
371: @pytest.mark.parametrize("condition,expected", [
372:     (True, "branch-a"),
373:     (False, "branch-b"),
374: ])
375: async def test_workflow_branches(workflow_env, condition, expected):
376:     """Ensure all code paths are tested"""
377:     # Test implementation
378:     pass
379: ```
380: 
381: ### Activity Coverage
382: 
383: **Target**: ≥80% coverage of activity logic
384: 
385: ```python
386: # Test activity edge cases
387: @pytest.mark.parametrize("input,expected", [
388:     ("valid", "success"),
389:     ("", "empty-input-error"),
390:     (None, "null-input-error"),
391: ])
392: async def test_activity_edge_cases(activity_env, input, expected):
393:     """Test activity error handling"""
394:     # Test implementation
395:     pass
396: ```
397: 
398: ## Integration Test Organization
399: 
400: ### Test Structure
401: 
402: ```
403: tests/
404: ├── integration/
405: │   ├── conftest.py              # Shared fixtures
406: │   ├── test_order_workflow.py   # Order processing tests
407: │   ├── test_payment_workflow.py # Payment tests
408: │   └── test_fulfillment_workflow.py
409: ├── unit/
410: │   ├── test_order_activities.py
411: │   └── test_payment_activities.py
412: └── fixtures/
413:     └── test_data.py             # Test data builders
414: ```
415: 
416: ### Shared Fixtures
417: 
418: ```python
419: # conftest.py
420: import pytest
421: from temporalio.testing import WorkflowEnvironment
422: 
423: @pytest.fixture(scope="session")
424: async def workflow_env():
425:     """Session-scoped environment for integration tests"""
426:     env = await WorkflowEnvironment.start_time_skipping()
427:     yield env
428:     await env.shutdown()
429: 
430: @pytest.fixture
431: def mock_payment_service():
432:     """Mock external payment service"""
433:     return Mock()
434: 
435: @pytest.fixture
436: def mock_inventory_service():
437:     """Mock external inventory service"""
438:     return Mock()
439: ```
440: 
441: ## Best Practices
442: 
443: 1. **Mock External Dependencies**: Never call real APIs in tests
444: 2. **Test Error Scenarios**: Verify compensation and retry logic
445: 3. **Parallel Testing**: Use pytest-xdist for faster test runs
446: 4. **Isolated Tests**: Each test should be independent
447: 5. **Clear Assertions**: Verify both results and side effects
448: 6. **Coverage Target**: ≥80% for critical workflows
449: 7. **Fast Execution**: Use time-skipping, avoid real delays
450: 
451: ## Additional Resources
452: 
453: - Mocking Strategies: docs.temporal.io/develop/python/testing-suite
454: - pytest Best Practices: docs.pytest.org/en/stable/goodpractices.html
455: - Python SDK Samples: github.com/temporalio/samples-python
````

## File: guides/temporal-python-testing/resources/local-setup.md
````markdown
  1: # Local Development Setup for Temporal Python Testing
  2: 
  3: Comprehensive guide for setting up local Temporal development environment with pytest integration and coverage tracking.
  4: 
  5: ## Temporal Server Setup with Docker Compose
  6: 
  7: ### Basic Docker Compose Configuration
  8: 
  9: ```yaml
 10: # docker-compose.yml
 11: version: "3.8"
 12: 
 13: services:
 14:   temporal:
 15:     image: temporalio/auto-setup:latest
 16:     container_name: temporal-dev
 17:     ports:
 18:       - "7233:7233" # Temporal server
 19:       - "8233:8233" # Web UI
 20:     environment:
 21:       - DB=postgresql
 22:       - POSTGRES_USER=temporal
 23:       - POSTGRES_PWD=temporal
 24:       - POSTGRES_SEEDS=postgresql
 25:       - DYNAMIC_CONFIG_FILE_PATH=config/dynamicconfig/development-sql.yaml
 26:     depends_on:
 27:       - postgresql
 28: 
 29:   postgresql:
 30:     image: postgres:14-alpine
 31:     container_name: temporal-postgres
 32:     environment:
 33:       - POSTGRES_USER=temporal
 34:       - POSTGRES_PASSWORD=temporal
 35:       - POSTGRES_DB=temporal
 36:     ports:
 37:       - "5432:5432"
 38:     volumes:
 39:       - postgres_data:/var/lib/postgresql/data
 40: 
 41:   temporal-ui:
 42:     image: temporalio/ui:latest
 43:     container_name: temporal-ui
 44:     depends_on:
 45:       - temporal
 46:     environment:
 47:       - TEMPORAL_ADDRESS=temporal:7233
 48:       - TEMPORAL_CORS_ORIGINS=http://localhost:3000
 49:     ports:
 50:       - "8080:8080"
 51: 
 52: volumes:
 53:   postgres_data:
 54: ```
 55: 
 56: ### Starting Local Server
 57: 
 58: ```bash
 59: # Start Temporal server
 60: docker-compose up -d
 61: 
 62: # Verify server is running
 63: docker-compose ps
 64: 
 65: # View logs
 66: docker-compose logs -f temporal
 67: 
 68: # Access Temporal Web UI
 69: open http://localhost:8080
 70: 
 71: # Stop server
 72: docker-compose down
 73: 
 74: # Reset data (clean slate)
 75: docker-compose down -v
 76: ```
 77: 
 78: ### Health Check Script
 79: 
 80: ```python
 81: # scripts/health_check.py
 82: import asyncio
 83: from temporalio.client import Client
 84: 
 85: async def check_temporal_health():
 86:     """Verify Temporal server is accessible"""
 87:     try:
 88:         client = await Client.connect("localhost:7233")
 89:         print("✓ Connected to Temporal server")
 90: 
 91:         # Test workflow execution
 92:         from temporalio.worker import Worker
 93: 
 94:         @workflow.defn
 95:         class HealthCheckWorkflow:
 96:             @workflow.run
 97:             async def run(self) -> str:
 98:                 return "healthy"
 99: 
100:         async with Worker(
101:             client,
102:             task_queue="health-check",
103:             workflows=[HealthCheckWorkflow],
104:         ):
105:             result = await client.execute_workflow(
106:                 HealthCheckWorkflow.run,
107:                 id="health-check",
108:                 task_queue="health-check",
109:             )
110:             print(f"✓ Workflow execution successful: {result}")
111: 
112:         return True
113: 
114:     except Exception as e:
115:         print(f"✗ Health check failed: {e}")
116:         return False
117: 
118: if __name__ == "__main__":
119:     asyncio.run(check_temporal_health())
120: ```
121: 
122: ## pytest Configuration
123: 
124: ### Project Structure
125: 
126: ```
127: temporal-project/
128: ├── docker-compose.yml
129: ├── pyproject.toml
130: ├── pytest.ini
131: ├── requirements.txt
132: ├── src/
133: │   ├── workflows/
134: │   │   ├── __init__.py
135: │   │   ├── order_workflow.py
136: │   │   └── payment_workflow.py
137: │   └── activities/
138: │       ├── __init__.py
139: │       ├── payment_activities.py
140: │       └── inventory_activities.py
141: ├── tests/
142: │   ├── conftest.py
143: │   ├── unit/
144: │   │   ├── test_workflows.py
145: │   │   └── test_activities.py
146: │   ├── integration/
147: │   │   └── test_order_flow.py
148: │   └── replay/
149: │       └── test_workflow_replay.py
150: └── scripts/
151:     ├── health_check.py
152:     └── export_histories.py
153: ```
154: 
155: ### pytest Configuration
156: 
157: ```ini
158: # pytest.ini
159: [pytest]
160: asyncio_mode = auto
161: testpaths = tests
162: python_files = test_*.py
163: python_classes = Test*
164: python_functions = test_*
165: 
166: # Markers for test categorization
167: markers =
168:     unit: Unit tests (fast, isolated)
169:     integration: Integration tests (require Temporal server)
170:     replay: Replay tests (require production histories)
171:     slow: Slow running tests
172: 
173: # Coverage settings
174: addopts =
175:     --verbose
176:     --strict-markers
177:     --cov=src
178:     --cov-report=term-missing
179:     --cov-report=html
180:     --cov-fail-under=80
181: 
182: # Async test timeout
183: asyncio_default_fixture_loop_scope = function
184: ```
185: 
186: ### Shared Test Fixtures
187: 
188: ```python
189: # tests/conftest.py
190: import pytest
191: from temporalio.testing import WorkflowEnvironment
192: from temporalio.client import Client
193: 
194: @pytest.fixture(scope="session")
195: def event_loop():
196:     """Provide event loop for async fixtures"""
197:     import asyncio
198:     loop = asyncio.get_event_loop_policy().new_event_loop()
199:     yield loop
200:     loop.close()
201: 
202: @pytest.fixture(scope="session")
203: async def temporal_client():
204:     """Provide Temporal client connected to local server"""
205:     client = await Client.connect("localhost:7233")
206:     yield client
207:     await client.close()
208: 
209: @pytest.fixture(scope="module")
210: async def workflow_env():
211:     """Module-scoped time-skipping environment"""
212:     env = await WorkflowEnvironment.start_time_skipping()
213:     yield env
214:     await env.shutdown()
215: 
216: @pytest.fixture
217: def activity_env():
218:     """Function-scoped activity environment"""
219:     from temporalio.testing import ActivityEnvironment
220:     return ActivityEnvironment()
221: 
222: @pytest.fixture
223: async def test_worker(temporal_client, workflow_env):
224:     """Pre-configured test worker"""
225:     from temporalio.worker import Worker
226:     from src.workflows import OrderWorkflow, PaymentWorkflow
227:     from src.activities import process_payment, update_inventory
228: 
229:     return Worker(
230:         workflow_env.client,
231:         task_queue="test-queue",
232:         workflows=[OrderWorkflow, PaymentWorkflow],
233:         activities=[process_payment, update_inventory],
234:     )
235: ```
236: 
237: ### Dependencies
238: 
239: ```txt
240: # requirements.txt
241: temporalio>=1.5.0
242: pytest>=7.4.0
243: pytest-asyncio>=0.21.0
244: pytest-cov>=4.1.0
245: pytest-xdist>=3.3.0  # Parallel test execution
246: ```
247: 
248: ```toml
249: # pyproject.toml
250: [build-system]
251: requires = ["setuptools>=61.0"]
252: build-backend = "setuptools.build_backend"
253: 
254: [project]
255: name = "temporal-project"
256: version = "0.1.0"
257: requires-python = ">=3.10"
258: dependencies = [
259:     "temporalio>=1.5.0",
260: ]
261: 
262: [project.optional-dependencies]
263: dev = [
264:     "pytest>=7.4.0",
265:     "pytest-asyncio>=0.21.0",
266:     "pytest-cov>=4.1.0",
267:     "pytest-xdist>=3.3.0",
268: ]
269: 
270: [tool.pytest.ini_options]
271: asyncio_mode = "auto"
272: testpaths = ["tests"]
273: ```
274: 
275: ## Coverage Configuration
276: 
277: ### Coverage Settings
278: 
279: ```ini
280: # .coveragerc
281: [run]
282: source = src
283: omit =
284:     */tests/*
285:     */venv/*
286:     */__pycache__/*
287: 
288: [report]
289: exclude_lines =
290:     # Exclude type checking blocks
291:     if TYPE_CHECKING:
292:     # Exclude debug code
293:     def __repr__
294:     # Exclude abstract methods
295:     @abstractmethod
296:     # Exclude pass statements
297:     pass
298: 
299: [html]
300: directory = htmlcov
301: ```
302: 
303: ### Running Tests with Coverage
304: 
305: ```bash
306: # Run all tests with coverage
307: pytest --cov=src --cov-report=term-missing
308: 
309: # Generate HTML coverage report
310: pytest --cov=src --cov-report=html
311: open htmlcov/index.html
312: 
313: # Run specific test categories
314: pytest -m unit  # Unit tests only
315: pytest -m integration  # Integration tests only
316: pytest -m "not slow"  # Skip slow tests
317: 
318: # Parallel execution (faster)
319: pytest -n auto  # Use all CPU cores
320: 
321: # Fail if coverage below threshold
322: pytest --cov=src --cov-fail-under=80
323: ```
324: 
325: ### Coverage Report Example
326: 
327: ```
328: ---------- coverage: platform darwin, python 3.11.5 -----------
329: Name                                Stmts   Miss  Cover   Missing
330: -----------------------------------------------------------------
331: src/__init__.py                         0      0   100%
332: src/activities/__init__.py              2      0   100%
333: src/activities/inventory.py            45      3    93%   78-80
334: src/activities/payment.py              38      0   100%
335: src/workflows/__init__.py               2      0   100%
336: src/workflows/order_workflow.py        67      5    93%   45-49
337: src/workflows/payment_workflow.py      52      0   100%
338: -----------------------------------------------------------------
339: TOTAL                                 206      8    96%
340: 
341: 10 files skipped due to complete coverage.
342: ```
343: 
344: ## Development Workflow
345: 
346: ### Daily Development Flow
347: 
348: ```bash
349: # 1. Start Temporal server
350: docker-compose up -d
351: 
352: # 2. Verify server health
353: python scripts/health_check.py
354: 
355: # 3. Run tests during development
356: pytest tests/unit/ --verbose
357: 
358: # 4. Run full test suite before commit
359: pytest --cov=src --cov-report=term-missing
360: 
361: # 5. Check coverage
362: open htmlcov/index.html
363: 
364: # 6. Stop server
365: docker-compose down
366: ```
367: 
368: ### Pre-Commit Hook
369: 
370: ```bash
371: # .git/hooks/pre-commit
372: #!/bin/bash
373: 
374: echo "Running tests..."
375: pytest --cov=src --cov-fail-under=80
376: 
377: if [ $? -ne 0 ]; then
378:     echo "Tests failed. Commit aborted."
379:     exit 1
380: fi
381: 
382: echo "All tests passed!"
383: ```
384: 
385: ### Makefile for Common Tasks
386: 
387: ```makefile
388: # Makefile
389: .PHONY: setup test test-unit test-integration coverage clean
390: 
391: setup:
392: 	docker-compose up -d
393: 	pip install -r requirements.txt
394: 	python scripts/health_check.py
395: 
396: test:
397: 	pytest --cov=src --cov-report=term-missing
398: 
399: test-unit:
400: 	pytest -m unit --verbose
401: 
402: test-integration:
403: 	pytest -m integration --verbose
404: 
405: test-replay:
406: 	pytest -m replay --verbose
407: 
408: test-parallel:
409: 	pytest -n auto --cov=src
410: 
411: coverage:
412: 	pytest --cov=src --cov-report=html
413: 	open htmlcov/index.html
414: 
415: clean:
416: 	docker-compose down -v
417: 	rm -rf .pytest_cache htmlcov .coverage
418: 
419: ci:
420: 	docker-compose up -d
421: 	sleep 10  # Wait for Temporal to start
422: 	pytest --cov=src --cov-fail-under=80
423: 	docker-compose down
424: ```
425: 
426: ### CI/CD Example
427: 
428: ```yaml
429: # .github/workflows/test.yml
430: name: Tests
431: 
432: on:
433:   push:
434:     branches: [main]
435:   pull_request:
436:     branches: [main]
437: 
438: jobs:
439:   test:
440:     runs-on: ubuntu-latest
441: 
442:     steps:
443:       - uses: actions/checkout@v3
444: 
445:       - name: Set up Python
446:         uses: actions/setup-python@v4
447:         with:
448:           python-version: "3.11"
449: 
450:       - name: Start Temporal server
451:         run: docker-compose up -d
452: 
453:       - name: Wait for Temporal
454:         run: sleep 10
455: 
456:       - name: Install dependencies
457:         run: |
458:           pip install -r requirements.txt
459: 
460:       - name: Run tests with coverage
461:         run: |
462:           pytest --cov=src --cov-report=xml --cov-fail-under=80
463: 
464:       - name: Upload coverage
465:         uses: codecov/codecov-action@v3
466:         with:
467:           file: ./coverage.xml
468: 
469:       - name: Cleanup
470:         if: always()
471:         run: docker-compose down
472: ```
473: 
474: ## Debugging Tips
475: 
476: ### Enable Temporal SDK Logging
477: 
478: ```python
479: import logging
480: 
481: # Enable debug logging for Temporal SDK
482: logging.basicConfig(level=logging.DEBUG)
483: temporal_logger = logging.getLogger("temporalio")
484: temporal_logger.setLevel(logging.DEBUG)
485: ```
486: 
487: ### Interactive Debugging
488: 
489: ```python
490: # Add breakpoint in test
491: @pytest.mark.asyncio
492: async def test_workflow_with_breakpoint(workflow_env):
493:     import pdb; pdb.set_trace()  # Debug here
494: 
495:     async with Worker(...):
496:         result = await workflow_env.client.execute_workflow(...)
497: ```
498: 
499: ### Temporal Web UI
500: 
501: ```bash
502: # Access Web UI at http://localhost:8080
503: # - View workflow executions
504: # - Inspect event history
505: # - Replay workflows
506: # - Monitor workers
507: ```
508: 
509: ## Best Practices
510: 
511: 1. **Isolated Environment**: Use Docker Compose for reproducible local setup
512: 2. **Health Checks**: Always verify Temporal server before running tests
513: 3. **Fast Feedback**: Use pytest markers to run unit tests quickly
514: 4. **Coverage Targets**: Maintain ≥80% code coverage
515: 5. **Parallel Testing**: Use pytest-xdist for faster test runs
516: 6. **CI/CD Integration**: Automated testing on every commit
517: 7. **Cleanup**: Clear Docker volumes between test runs if needed
518: 
519: ## Troubleshooting
520: 
521: **Issue: Temporal server not starting**
522: 
523: ```bash
524: # Check logs
525: docker-compose logs temporal
526: 
527: # Reset database
528: docker-compose down -v
529: docker-compose up -d
530: ```
531: 
532: **Issue: Tests timing out**
533: 
534: ```python
535: # Increase timeout in pytest.ini
536: asyncio_default_timeout = 30
537: ```
538: 
539: **Issue: Port already in use**
540: 
541: ```bash
542: # Find process using port 7233
543: lsof -i :7233
544: 
545: # Kill process or change port in docker-compose.yml
546: ```
547: 
548: ## Additional Resources
549: 
550: - Temporal Local Development: docs.temporal.io/develop/python/local-dev
551: - pytest Documentation: docs.pytest.org
552: - Docker Compose: docs.docker.com/compose
553: - pytest-asyncio: github.com/pytest-dev/pytest-asyncio
````

## File: guides/temporal-python-testing/resources/replay-testing.md
````markdown
  1: # Replay Testing for Determinism and Compatibility
  2: 
  3: Comprehensive guide for validating workflow determinism and ensuring safe code changes using replay testing.
  4: 
  5: ## What is Replay Testing?
  6: 
  7: **Purpose**: Verify that workflow code changes are backward-compatible with existing workflow executions
  8: 
  9: **How it works**:
 10: 
 11: 1. Temporal records every workflow decision as Event History
 12: 2. Replay testing re-executes workflow code against recorded history
 13: 3. If new code makes same decisions → deterministic (safe to deploy)
 14: 4. If decisions differ → non-deterministic (breaking change)
 15: 
 16: **Critical Use Cases**:
 17: 
 18: - Deploying workflow code changes to production
 19: - Validating refactoring doesn't break running workflows
 20: - CI/CD automated compatibility checks
 21: - Version migration validation
 22: 
 23: ## Basic Replay Testing
 24: 
 25: ### Replayer Setup
 26: 
 27: ```python
 28: from temporalio.worker import Replayer
 29: from temporalio.client import Client
 30: 
 31: async def test_workflow_replay():
 32:     """Test workflow against production history"""
 33: 
 34:     # Connect to Temporal server
 35:     client = await Client.connect("localhost:7233")
 36: 
 37:     # Create replayer with current workflow code
 38:     replayer = Replayer(
 39:         workflows=[OrderWorkflow, PaymentWorkflow]
 40:     )
 41: 
 42:     # Fetch workflow history from production
 43:     handle = client.get_workflow_handle("order-123")
 44:     history = await handle.fetch_history()
 45: 
 46:     # Replay history with current code
 47:     await replayer.replay_workflow(history)
 48:     # Success = deterministic, Exception = breaking change
 49: ```
 50: 
 51: ### Testing Against Multiple Histories
 52: 
 53: ```python
 54: import pytest
 55: from temporalio.worker import Replayer
 56: 
 57: @pytest.mark.asyncio
 58: async def test_replay_multiple_workflows():
 59:     """Replay against multiple production histories"""
 60: 
 61:     replayer = Replayer(workflows=[OrderWorkflow])
 62: 
 63:     # Test against different workflow executions
 64:     workflow_ids = [
 65:         "order-success-123",
 66:         "order-cancelled-456",
 67:         "order-retry-789",
 68:     ]
 69: 
 70:     for workflow_id in workflow_ids:
 71:         handle = client.get_workflow_handle(workflow_id)
 72:         history = await handle.fetch_history()
 73: 
 74:         # Replay should succeed for all variants
 75:         await replayer.replay_workflow(history)
 76: ```
 77: 
 78: ## Determinism Validation
 79: 
 80: ### Common Non-Deterministic Patterns
 81: 
 82: **Problem: Random Number Generation**
 83: 
 84: ```python
 85: # ❌ Non-deterministic (breaks replay)
 86: @workflow.defn
 87: class BadWorkflow:
 88:     @workflow.run
 89:     async def run(self) -> int:
 90:         return random.randint(1, 100)  # Different on replay!
 91: 
 92: # ✅ Deterministic (safe for replay)
 93: @workflow.defn
 94: class GoodWorkflow:
 95:     @workflow.run
 96:     async def run(self) -> int:
 97:         return workflow.random().randint(1, 100)  # Deterministic random
 98: ```
 99: 
100: **Problem: Current Time**
101: 
102: ```python
103: # ❌ Non-deterministic
104: @workflow.defn
105: class BadWorkflow:
106:     @workflow.run
107:     async def run(self) -> str:
108:         now = datetime.now()  # Different on replay!
109:         return now.isoformat()
110: 
111: # ✅ Deterministic
112: @workflow.defn
113: class GoodWorkflow:
114:     @workflow.run
115:     async def run(self) -> str:
116:         now = workflow.now()  # Deterministic time
117:         return now.isoformat()
118: ```
119: 
120: **Problem: Direct External Calls**
121: 
122: ```python
123: # ❌ Non-deterministic
124: @workflow.defn
125: class BadWorkflow:
126:     @workflow.run
127:     async def run(self) -> dict:
128:         response = requests.get("https://api.example.com/data")  # External call!
129:         return response.json()
130: 
131: # ✅ Deterministic
132: @workflow.defn
133: class GoodWorkflow:
134:     @workflow.run
135:     async def run(self) -> dict:
136:         # Use activity for external calls
137:         return await workflow.execute_activity(
138:             fetch_external_data,
139:             start_to_close_timeout=timedelta(seconds=30),
140:         )
141: ```
142: 
143: ### Testing Determinism
144: 
145: ```python
146: @pytest.mark.asyncio
147: async def test_workflow_determinism():
148:     """Verify workflow produces same output on multiple runs"""
149: 
150:     @workflow.defn
151:     class DeterministicWorkflow:
152:         @workflow.run
153:         async def run(self, seed: int) -> list[int]:
154:             # Use workflow.random() for determinism
155:             rng = workflow.random()
156:             rng.seed(seed)
157:             return [rng.randint(1, 100) for _ in range(10)]
158: 
159:     env = await WorkflowEnvironment.start_time_skipping()
160: 
161:     # Run workflow twice with same input
162:     results = []
163:     for i in range(2):
164:         async with Worker(
165:             env.client,
166:             task_queue="test",
167:             workflows=[DeterministicWorkflow],
168:         ):
169:             result = await env.client.execute_workflow(
170:                 DeterministicWorkflow.run,
171:                 42,  # Same seed
172:                 id=f"determinism-test-{i}",
173:                 task_queue="test",
174:             )
175:             results.append(result)
176: 
177:     await env.shutdown()
178: 
179:     # Verify identical outputs
180:     assert results[0] == results[1]
181: ```
182: 
183: ## Production History Replay
184: 
185: ### Exporting Workflow History
186: 
187: ```python
188: from temporalio.client import Client
189: 
190: async def export_workflow_history(workflow_id: str, output_file: str):
191:     """Export workflow history for replay testing"""
192: 
193:     client = await Client.connect("production.temporal.io:7233")
194: 
195:     # Fetch workflow history
196:     handle = client.get_workflow_handle(workflow_id)
197:     history = await handle.fetch_history()
198: 
199:     # Save to file for replay testing
200:     with open(output_file, "wb") as f:
201:         f.write(history.SerializeToString())
202: 
203:     print(f"Exported history to {output_file}")
204: ```
205: 
206: ### Replaying from File
207: 
208: ```python
209: from temporalio.worker import Replayer
210: from temporalio.api.history.v1 import History
211: 
212: async def test_replay_from_file():
213:     """Replay workflow from exported history file"""
214: 
215:     # Load history from file
216:     with open("workflow_histories/order-123.pb", "rb") as f:
217:         history = History.FromString(f.read())
218: 
219:     # Replay with current workflow code
220:     replayer = Replayer(workflows=[OrderWorkflow])
221:     await replayer.replay_workflow(history)
222:     # Success = safe to deploy
223: ```
224: 
225: ## CI/CD Integration Patterns
226: 
227: ### GitHub Actions Example
228: 
229: ```yaml
230: # .github/workflows/replay-tests.yml
231: name: Replay Tests
232: 
233: on:
234:   pull_request:
235:     branches: [main]
236: 
237: jobs:
238:   replay-tests:
239:     runs-on: ubuntu-latest
240: 
241:     steps:
242:       - uses: actions/checkout@v3
243: 
244:       - name: Set up Python
245:         uses: actions/setup-python@v4
246:         with:
247:           python-version: "3.11"
248: 
249:       - name: Install dependencies
250:         run: |
251:           pip install -r requirements.txt
252:           pip install pytest pytest-asyncio
253: 
254:       - name: Download production histories
255:         run: |
256:           # Fetch recent workflow histories from production
257:           python scripts/export_histories.py
258: 
259:       - name: Run replay tests
260:         run: |
261:           pytest tests/replay/ --verbose
262: 
263:       - name: Upload results
264:         if: failure()
265:         uses: actions/upload-artifact@v3
266:         with:
267:           name: replay-failures
268:           path: replay-failures/
269: ```
270: 
271: ### Automated History Export
272: 
273: ```python
274: # scripts/export_histories.py
275: import asyncio
276: from temporalio.client import Client
277: from datetime import datetime, timedelta
278: 
279: async def export_recent_histories():
280:     """Export recent production workflow histories"""
281: 
282:     client = await Client.connect("production.temporal.io:7233")
283: 
284:     # Query recent completed workflows
285:     workflows = client.list_workflows(
286:         query="WorkflowType='OrderWorkflow' AND CloseTime > '7 days ago'"
287:     )
288: 
289:     count = 0
290:     async for workflow in workflows:
291:         # Export history
292:         history = await workflow.fetch_history()
293: 
294:         # Save to file
295:         filename = f"workflow_histories/{workflow.id}.pb"
296:         with open(filename, "wb") as f:
297:             f.write(history.SerializeToString())
298: 
299:         count += 1
300:         if count >= 100:  # Limit to 100 most recent
301:             break
302: 
303:     print(f"Exported {count} workflow histories")
304: 
305: if __name__ == "__main__":
306:     asyncio.run(export_recent_histories())
307: ```
308: 
309: ### Replay Test Suite
310: 
311: ```python
312: # tests/replay/test_workflow_replay.py
313: import pytest
314: import glob
315: from temporalio.worker import Replayer
316: from temporalio.api.history.v1 import History
317: from workflows import OrderWorkflow, PaymentWorkflow
318: 
319: @pytest.mark.asyncio
320: async def test_replay_all_histories():
321:     """Replay all production histories"""
322: 
323:     replayer = Replayer(
324:         workflows=[OrderWorkflow, PaymentWorkflow]
325:     )
326: 
327:     # Load all history files
328:     history_files = glob.glob("workflow_histories/*.pb")
329: 
330:     failures = []
331:     for history_file in history_files:
332:         try:
333:             with open(history_file, "rb") as f:
334:                 history = History.FromString(f.read())
335: 
336:             await replayer.replay_workflow(history)
337:             print(f"✓ {history_file}")
338: 
339:         except Exception as e:
340:             failures.append((history_file, str(e)))
341:             print(f"✗ {history_file}: {e}")
342: 
343:     # Report failures
344:     if failures:
345:         pytest.fail(
346:             f"Replay failed for {len(failures)} workflows:\n"
347:             + "\n".join(f"  {file}: {error}" for file, error in failures)
348:         )
349: ```
350: 
351: ## Version Compatibility Testing
352: 
353: ### Testing Code Evolution
354: 
355: ```python
356: @pytest.mark.asyncio
357: async def test_workflow_version_compatibility():
358:     """Test workflow with version changes"""
359: 
360:     @workflow.defn
361:     class EvolvingWorkflow:
362:         @workflow.run
363:         async def run(self) -> str:
364:             # Use versioning for safe code evolution
365:             version = workflow.get_version("feature-flag", 1, 2)
366: 
367:             if version == 1:
368:                 # Old behavior
369:                 return "version-1"
370:             else:
371:                 # New behavior
372:                 return "version-2"
373: 
374:     env = await WorkflowEnvironment.start_time_skipping()
375: 
376:     # Test version 1 behavior
377:     async with Worker(
378:         env.client,
379:         task_queue="test",
380:         workflows=[EvolvingWorkflow],
381:     ):
382:         result_v1 = await env.client.execute_workflow(
383:             EvolvingWorkflow.run,
384:             id="evolving-v1",
385:             task_queue="test",
386:         )
387:         assert result_v1 == "version-1"
388: 
389:         # Simulate workflow executing again with version 2
390:         result_v2 = await env.client.execute_workflow(
391:             EvolvingWorkflow.run,
392:             id="evolving-v2",
393:             task_queue="test",
394:         )
395:         # New workflows use version 2
396:         assert result_v2 == "version-2"
397: 
398:     await env.shutdown()
399: ```
400: 
401: ### Migration Strategy
402: 
403: ```python
404: # Phase 1: Add version check
405: @workflow.defn
406: class MigratingWorkflow:
407:     @workflow.run
408:     async def run(self) -> dict:
409:         version = workflow.get_version("new-logic", 1, 2)
410: 
411:         if version == 1:
412:             # Old logic (existing workflows)
413:             return await self._old_implementation()
414:         else:
415:             # New logic (new workflows)
416:             return await self._new_implementation()
417: 
418: # Phase 2: After all old workflows complete, remove old code
419: @workflow.defn
420: class MigratedWorkflow:
421:     @workflow.run
422:     async def run(self) -> dict:
423:         # Only new logic remains
424:         return await self._new_implementation()
425: ```
426: 
427: ## Best Practices
428: 
429: 1. **Replay Before Deploy**: Always run replay tests before deploying workflow changes
430: 2. **Export Regularly**: Continuously export production histories for testing
431: 3. **CI/CD Integration**: Automated replay testing in pull request checks
432: 4. **Version Tracking**: Use workflow.get_version() for safe code evolution
433: 5. **History Retention**: Keep representative workflow histories for regression testing
434: 6. **Determinism**: Never use random(), datetime.now(), or direct external calls
435: 7. **Comprehensive Testing**: Test against various workflow execution paths
436: 
437: ## Common Replay Errors
438: 
439: **Non-Deterministic Error**:
440: 
441: ```
442: WorkflowNonDeterministicError: Workflow command mismatch at position 5
443: Expected: ScheduleActivityTask(activity_id='activity-1')
444: Got: ScheduleActivityTask(activity_id='activity-2')
445: ```
446: 
447: **Solution**: Code change altered workflow decision sequence
448: 
449: **Version Mismatch Error**:
450: 
451: ```
452: WorkflowVersionError: Workflow version changed from 1 to 2 without using get_version()
453: ```
454: 
455: **Solution**: Use workflow.get_version() for backward-compatible changes
456: 
457: ## Additional Resources
458: 
459: - Replay Testing: docs.temporal.io/develop/python/testing-suite#replay-testing
460: - Workflow Versioning: docs.temporal.io/workflows#versioning
461: - Determinism Guide: docs.temporal.io/workflows#deterministic-constraints
462: - CI/CD Integration: github.com/temporalio/samples-python/tree/main/.github/workflows
````

## File: guides/temporal-python-testing/resources/unit-testing.md
````markdown
  1: # Unit Testing Temporal Workflows and Activities
  2: 
  3: Focused guide for testing individual workflows and activities in isolation using WorkflowEnvironment and ActivityEnvironment.
  4: 
  5: ## WorkflowEnvironment with Time-Skipping
  6: 
  7: **Purpose**: Test workflows in isolation with instant time progression (month-long workflows → seconds)
  8: 
  9: ### Basic Setup Pattern
 10: 
 11: ```python
 12: import pytest
 13: from temporalio.testing import WorkflowEnvironment
 14: from temporalio.worker import Worker
 15: 
 16: @pytest.fixture
 17: async def workflow_env():
 18:     """Reusable time-skipping test environment"""
 19:     env = await WorkflowEnvironment.start_time_skipping()
 20:     yield env
 21:     await env.shutdown()
 22: 
 23: @pytest.mark.asyncio
 24: async def test_workflow_execution(workflow_env):
 25:     """Test workflow with time-skipping"""
 26:     async with Worker(
 27:         workflow_env.client,
 28:         task_queue="test-queue",
 29:         workflows=[YourWorkflow],
 30:         activities=[your_activity],
 31:     ):
 32:         result = await workflow_env.client.execute_workflow(
 33:             YourWorkflow.run,
 34:             "test-input",
 35:             id="test-wf-id",
 36:             task_queue="test-queue",
 37:         )
 38:         assert result == "expected-output"
 39: ```
 40: 
 41: **Key Benefits**:
 42: 
 43: - `workflow.sleep(timedelta(days=30))` completes instantly
 44: - Fast feedback loop (milliseconds vs hours)
 45: - Deterministic test execution
 46: 
 47: ### Time-Skipping Examples
 48: 
 49: **Sleep Advancement**:
 50: 
 51: ```python
 52: @pytest.mark.asyncio
 53: async def test_workflow_with_delays(workflow_env):
 54:     """Workflow sleeps are instant in time-skipping mode"""
 55: 
 56:     @workflow.defn
 57:     class DelayedWorkflow:
 58:         @workflow.run
 59:         async def run(self) -> str:
 60:             await workflow.sleep(timedelta(hours=24))  # Instant in tests
 61:             return "completed"
 62: 
 63:     async with Worker(
 64:         workflow_env.client,
 65:         task_queue="test",
 66:         workflows=[DelayedWorkflow],
 67:     ):
 68:         result = await workflow_env.client.execute_workflow(
 69:             DelayedWorkflow.run,
 70:             id="delayed-wf",
 71:             task_queue="test",
 72:         )
 73:         assert result == "completed"
 74: ```
 75: 
 76: **Manual Time Control**:
 77: 
 78: ```python
 79: @pytest.mark.asyncio
 80: async def test_workflow_manual_time(workflow_env):
 81:     """Manually advance time for precise control"""
 82: 
 83:     handle = await workflow_env.client.start_workflow(
 84:         TimeBasedWorkflow.run,
 85:         id="time-wf",
 86:         task_queue="test",
 87:     )
 88: 
 89:     # Advance time by specific amount
 90:     await workflow_env.sleep(timedelta(hours=1))
 91: 
 92:     # Verify intermediate state via query
 93:     state = await handle.query(TimeBasedWorkflow.get_state)
 94:     assert state == "processing"
 95: 
 96:     # Advance to completion
 97:     await workflow_env.sleep(timedelta(hours=23))
 98:     result = await handle.result()
 99:     assert result == "completed"
100: ```
101: 
102: ### Testing Workflow Logic
103: 
104: **Decision Testing**:
105: 
106: ```python
107: @pytest.mark.asyncio
108: async def test_workflow_branching(workflow_env):
109:     """Test different execution paths"""
110: 
111:     @workflow.defn
112:     class ConditionalWorkflow:
113:         @workflow.run
114:         async def run(self, condition: bool) -> str:
115:             if condition:
116:                 return "path-a"
117:             return "path-b"
118: 
119:     async with Worker(
120:         workflow_env.client,
121:         task_queue="test",
122:         workflows=[ConditionalWorkflow],
123:     ):
124:         # Test true path
125:         result_a = await workflow_env.client.execute_workflow(
126:             ConditionalWorkflow.run,
127:             True,
128:             id="cond-wf-true",
129:             task_queue="test",
130:         )
131:         assert result_a == "path-a"
132: 
133:         # Test false path
134:         result_b = await workflow_env.client.execute_workflow(
135:             ConditionalWorkflow.run,
136:             False,
137:             id="cond-wf-false",
138:             task_queue="test",
139:         )
140:         assert result_b == "path-b"
141: ```
142: 
143: ## ActivityEnvironment Testing
144: 
145: **Purpose**: Test activities in isolation without workflows or Temporal server
146: 
147: ### Basic Activity Test
148: 
149: ```python
150: from temporalio.testing import ActivityEnvironment
151: 
152: async def test_activity_basic():
153:     """Test activity without workflow context"""
154: 
155:     @activity.defn
156:     async def process_data(input: str) -> str:
157:         return input.upper()
158: 
159:     env = ActivityEnvironment()
160:     result = await env.run(process_data, "test")
161:     assert result == "TEST"
162: ```
163: 
164: ### Testing Activity Context
165: 
166: **Heartbeat Testing**:
167: 
168: ```python
169: async def test_activity_heartbeat():
170:     """Verify heartbeat calls"""
171: 
172:     @activity.defn
173:     async def long_running_activity(total_items: int) -> int:
174:         for i in range(total_items):
175:             activity.heartbeat(i)  # Report progress
176:             await asyncio.sleep(0.1)
177:         return total_items
178: 
179:     env = ActivityEnvironment()
180:     result = await env.run(long_running_activity, 10)
181:     assert result == 10
182: ```
183: 
184: **Cancellation Testing**:
185: 
186: ```python
187: async def test_activity_cancellation():
188:     """Test activity cancellation handling"""
189: 
190:     @activity.defn
191:     async def cancellable_activity() -> str:
192:         try:
193:             while True:
194:                 if activity.is_cancelled():
195:                     return "cancelled"
196:                 await asyncio.sleep(0.1)
197:         except asyncio.CancelledError:
198:             return "cancelled"
199: 
200:     env = ActivityEnvironment(cancellation_reason="test-cancel")
201:     result = await env.run(cancellable_activity)
202:     assert result == "cancelled"
203: ```
204: 
205: ### Testing Error Handling
206: 
207: **Exception Propagation**:
208: 
209: ```python
210: async def test_activity_error():
211:     """Test activity error handling"""
212: 
213:     @activity.defn
214:     async def failing_activity(should_fail: bool) -> str:
215:         if should_fail:
216:             raise ApplicationError("Validation failed", non_retryable=True)
217:         return "success"
218: 
219:     env = ActivityEnvironment()
220: 
221:     # Test success path
222:     result = await env.run(failing_activity, False)
223:     assert result == "success"
224: 
225:     # Test error path
226:     with pytest.raises(ApplicationError) as exc_info:
227:         await env.run(failing_activity, True)
228:     assert "Validation failed" in str(exc_info.value)
229: ```
230: 
231: ## Pytest Integration Patterns
232: 
233: ### Shared Fixtures
234: 
235: ```python
236: # conftest.py
237: import pytest
238: from temporalio.testing import WorkflowEnvironment
239: 
240: @pytest.fixture(scope="module")
241: async def workflow_env():
242:     """Module-scoped environment (reused across tests)"""
243:     env = await WorkflowEnvironment.start_time_skipping()
244:     yield env
245:     await env.shutdown()
246: 
247: @pytest.fixture
248: def activity_env():
249:     """Function-scoped environment (fresh per test)"""
250:     return ActivityEnvironment()
251: ```
252: 
253: ### Parameterized Tests
254: 
255: ```python
256: @pytest.mark.parametrize("input,expected", [
257:     ("test", "TEST"),
258:     ("hello", "HELLO"),
259:     ("123", "123"),
260: ])
261: async def test_activity_parameterized(activity_env, input, expected):
262:     """Test multiple input scenarios"""
263:     result = await activity_env.run(process_data, input)
264:     assert result == expected
265: ```
266: 
267: ## Best Practices
268: 
269: 1. **Fast Execution**: Use time-skipping for all workflow tests
270: 2. **Isolation**: Test workflows and activities separately
271: 3. **Shared Fixtures**: Reuse WorkflowEnvironment across related tests
272: 4. **Coverage Target**: ≥80% for workflow logic
273: 5. **Mock Activities**: Use ActivityEnvironment for activity-specific logic
274: 6. **Determinism**: Ensure test results are consistent across runs
275: 7. **Error Cases**: Test both success and failure scenarios
276: 
277: ## Common Patterns
278: 
279: **Testing Retry Logic**:
280: 
281: ```python
282: @pytest.mark.asyncio
283: async def test_workflow_with_retries(workflow_env):
284:     """Test activity retry behavior"""
285: 
286:     call_count = 0
287: 
288:     @activity.defn
289:     async def flaky_activity() -> str:
290:         nonlocal call_count
291:         call_count += 1
292:         if call_count < 3:
293:             raise Exception("Transient error")
294:         return "success"
295: 
296:     @workflow.defn
297:     class RetryWorkflow:
298:         @workflow.run
299:         async def run(self) -> str:
300:             return await workflow.execute_activity(
301:                 flaky_activity,
302:                 start_to_close_timeout=timedelta(seconds=10),
303:                 retry_policy=RetryPolicy(
304:                     initial_interval=timedelta(milliseconds=1),
305:                     maximum_attempts=5,
306:                 ),
307:             )
308: 
309:     async with Worker(
310:         workflow_env.client,
311:         task_queue="test",
312:         workflows=[RetryWorkflow],
313:         activities=[flaky_activity],
314:     ):
315:         result = await workflow_env.client.execute_workflow(
316:             RetryWorkflow.run,
317:             id="retry-wf",
318:             task_queue="test",
319:         )
320:         assert result == "success"
321:         assert call_count == 3  # Verify retry attempts
322: ```
323: 
324: ## Additional Resources
325: 
326: - Python SDK Testing: docs.temporal.io/develop/python/testing-suite
327: - pytest Documentation: docs.pytest.org
328: - Temporal Samples: github.com/temporalio/samples-python
````

## File: guides/temporal-python-testing/GUIDE.md
````markdown
  1: ---
  2: name: temporal-python-testing
  3: description: "Comprehensive testing approaches for Temporal workflows using pytest, progressive disclosure resources for specific testing scenarios."
  4: risk: unknown
  5: source: community
  6: date_added: "2026-02-27"
  7: ---
  8: 
  9: # Temporal Python Testing Strategies
 10: 
 11: Comprehensive testing approaches for Temporal workflows using pytest, progressive disclosure resources for specific testing scenarios.
 12: 
 13: ## Do not use this skill when
 14: 
 15: - The task is unrelated to temporal python testing strategies
 16: - You need a different domain or tool outside this scope
 17: 
 18: ## Instructions
 19: 
 20: - Clarify goals, constraints, and required inputs.
 21: - Apply relevant best practices and validate outcomes.
 22: - Provide actionable steps and verification.
 23: - For detailed testing examples, consult [unit-testing](resources/unit-testing.md), [integration-testing](resources/integration-testing.md), [replay-testing](resources/replay-testing.md), [local-setup](resources/local-setup.md).
 24: 
 25: ## Use this skill when
 26: 
 27: - **Unit testing workflows** - Fast tests with time-skipping
 28: - **Integration testing** - Workflows with mocked activities
 29: - **Replay testing** - Validate determinism against production histories
 30: - **Local development** - Set up Temporal server and pytest
 31: - **CI/CD integration** - Automated testing pipelines
 32: - **Coverage strategies** - Achieve ≥80% test coverage
 33: 
 34: ## Testing Philosophy
 35: 
 36: **Recommended Approach** (Source: docs.temporal.io/develop/python/testing-suite):
 37: 
 38: - Write majority as integration tests
 39: - Use pytest with async fixtures
 40: - Time-skipping enables fast feedback (month-long workflows → seconds)
 41: - Mock activities to isolate workflow logic
 42: - Validate determinism with replay testing
 43: 
 44: **Three Test Types**:
 45: 
 46: 1. **Unit**: Workflows with time-skipping, activities with ActivityEnvironment
 47: 2. **Integration**: Workers with mocked activities
 48: 3. **End-to-end**: Full Temporal server with real activities (use sparingly)
 49: 
 50: ## Available Resources
 51: 
 52: This skill provides detailed guidance through progressive disclosure. Load specific resources based on your testing needs:
 53: 
 54: ### Unit Testing Resources
 55: 
 56: **File**: `resources/unit-testing.md`
 57: **When to load**: Testing individual workflows or activities in isolation
 58: **Contains**:
 59: 
 60: - WorkflowEnvironment with time-skipping
 61: - ActivityEnvironment for activity testing
 62: - Fast execution of long-running workflows
 63: - Manual time advancement patterns
 64: - pytest fixtures and patterns
 65: 
 66: ### Integration Testing Resources
 67: 
 68: **File**: `resources/integration-testing.md`
 69: **When to load**: Testing workflows with mocked external dependencies
 70: **Contains**:
 71: 
 72: - Activity mocking strategies
 73: - Error injection patterns
 74: - Multi-activity workflow testing
 75: - Signal and query testing
 76: - Coverage strategies
 77: 
 78: ### Replay Testing Resources
 79: 
 80: **File**: `resources/replay-testing.md`
 81: **When to load**: Validating determinism or deploying workflow changes
 82: **Contains**:
 83: 
 84: - Determinism validation
 85: - Production history replay
 86: - CI/CD integration patterns
 87: - Version compatibility testing
 88: 
 89: ### Local Development Resources
 90: 
 91: **File**: `resources/local-setup.md`
 92: **When to load**: Setting up development environment
 93: **Contains**:
 94: 
 95: - Docker Compose configuration
 96: - pytest setup and configuration
 97: - Coverage tool integration
 98: - Development workflow
 99: 
100: ## Quick Start Guide
101: 
102: ### Basic Workflow Test
103: 
104: ```python
105: import pytest
106: from temporalio.testing import WorkflowEnvironment
107: from temporalio.worker import Worker
108: 
109: @pytest.fixture
110: async def workflow_env():
111:     env = await WorkflowEnvironment.start_time_skipping()
112:     yield env
113:     await env.shutdown()
114: 
115: @pytest.mark.asyncio
116: async def test_workflow(workflow_env):
117:     async with Worker(
118:         workflow_env.client,
119:         task_queue="test-queue",
120:         workflows=[YourWorkflow],
121:         activities=[your_activity],
122:     ):
123:         result = await workflow_env.client.execute_workflow(
124:             YourWorkflow.run,
125:             args,
126:             id="test-wf-id",
127:             task_queue="test-queue",
128:         )
129:         assert result == expected
130: ```
131: 
132: ### Basic Activity Test
133: 
134: ```python
135: from temporalio.testing import ActivityEnvironment
136: 
137: async def test_activity():
138:     env = ActivityEnvironment()
139:     result = await env.run(your_activity, "test-input")
140:     assert result == expected_output
141: ```
142: 
143: ## Coverage Targets
144: 
145: **Recommended Coverage** (Source: docs.temporal.io best practices):
146: 
147: - **Workflows**: ≥80% logic coverage
148: - **Activities**: ≥80% logic coverage
149: - **Integration**: Critical paths with mocked activities
150: - **Replay**: All workflow versions before deployment
151: 
152: ## Key Testing Principles
153: 
154: 1. **Time-Skipping** - Month-long workflows test in seconds
155: 2. **Mock Activities** - Isolate workflow logic from external dependencies
156: 3. **Replay Testing** - Validate determinism before deployment
157: 4. **High Coverage** - ≥80% target for production workflows
158: 5. **Fast Feedback** - Unit tests run in milliseconds
159: 
160: ## How to Use Resources
161: 
162: **Load specific resource when needed**:
163: 
164: - "Show me unit testing patterns" → Load `resources/unit-testing.md`
165: - "How do I mock activities?" → Load `resources/integration-testing.md`
166: - "Setup local Temporal server" → Load `resources/local-setup.md`
167: - "Validate determinism" → Load `resources/replay-testing.md`
168: 
169: ## Additional References
170: 
171: - Python SDK Testing: docs.temporal.io/develop/python/testing-suite
172: - Testing Patterns: github.com/temporalio/temporal/blob/main/docs/development/testing.md
173: - Python Samples: github.com/temporalio/samples-python
174: 
175: ## Limitations
176: - Use this skill only when the task clearly matches the scope described above.
177: - Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
178: - Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
````

## File: references/async-and-web-services.md
````markdown
1: # Async and web services
2: 
3: - Use async where the workload or framework warrants concurrent I/O. Identify blocking library calls before adding async wrappers. Use an asynchronous client or bounded offloading where appropriate. Keep CPU-intensive or durable jobs in a process or worker suited to the workload.
4: - Scope task lifetime to its owner. Use `asyncio.TaskGroup` where the supported interpreter and desired failure semantics fit. Set timeouts at useful boundaries, bound concurrency with a semaphore or worker pool, and release resources on cancellation. Preserve cancellation after cleanup. Verify timeout and sibling failure behavior deliberately.
5: - For FastAPI, follow the installed FastAPI and Pydantic versions. Define input and response schemas at the boundary. Keep auth, dependency lifetimes, and database session ownership explicit. Match the handler strategy to the driver and I/O model. Use database migrations and test transaction behavior. Never share one mutable async session across concurrent tasks.
6: - For Django, follow the established app boundaries, ORM, migrations, settings, and request model. Verify version-specific async ORM and transaction support before mixing sync and async work. Check the real ASGI or WSGI deployment when lifecycle or concurrency affects the change.
7: - Validate status codes, authorization, response shape, timeout and failure behavior, and database side effects through the appropriate application test client or integration harness. Treat in-process background callbacks and durable job delivery as different execution contracts.
8: 
9: Official references [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html), [FastAPI concurrency](https://fastapi.tiangolo.com/async/), and [Django documentation](https://docs.djangoproject.com/).
````

## File: references/error-analysis-and-resolution.md
````markdown
   1: # Error Analysis and Resolution Implementation Playbook
   2: 
   3: This file contains detailed patterns, checklists, and code samples referenced by the skill.
   4: 
   5: ## Error Detection and Classification
   6: 
   7: ### Error Taxonomy
   8: 
   9: Classify errors into these categories to inform your debugging strategy:
  10: 
  11: **By Severity:**
  12: - **Critical**: System down, data loss, security breach, complete service unavailability
  13: - **High**: Major feature broken, significant user impact, data corruption risk
  14: - **Medium**: Partial feature degradation, workarounds available, performance issues
  15: - **Low**: Minor bugs, cosmetic issues, edge cases with minimal impact
  16: 
  17: **By Type:**
  18: - **Runtime Errors**: Exceptions, crashes, segmentation faults, null pointer dereferences
  19: - **Logic Errors**: Incorrect behavior, wrong calculations, invalid state transitions
  20: - **Integration Errors**: API failures, network timeouts, external service issues
  21: - **Performance Errors**: Memory leaks, CPU spikes, slow queries, resource exhaustion
  22: - **Configuration Errors**: Missing environment variables, invalid settings, version mismatches
  23: - **Security Errors**: Authentication failures, authorization violations, injection attempts
  24: 
  25: **By Observability:**
  26: - **Deterministic**: Consistently reproducible with known inputs
  27: - **Intermittent**: Occurs sporadically, often timing or race condition related
  28: - **Environmental**: Only happens in specific environments or configurations
  29: - **Load-dependent**: Appears under high traffic or resource pressure
  30: 
  31: ### Error Detection Strategy
  32: 
  33: Implement multi-layered error detection:
  34: 
  35: 1. **Application-Level Instrumentation**: Use error tracking SDKs (Sentry, DataDog Error Tracking, Rollbar) to automatically capture unhandled exceptions with full context
  36: 2. **Health Check Endpoints**: Monitor `/health` and `/ready` endpoints to detect service degradation before user impact
  37: 3. **Synthetic Monitoring**: Run automated tests against production to catch issues proactively
  38: 4. **Real User Monitoring (RUM)**: Track actual user experience and frontend errors
  39: 5. **Log Pattern Analysis**: Use SIEM tools to identify error spikes and anomalous patterns
  40: 6. **APM Thresholds**: Alert on error rate increases, latency spikes, or throughput drops
  41: 
  42: ### Error Aggregation and Pattern Recognition
  43: 
  44: Group related errors to identify systemic issues:
  45: 
  46: - **Fingerprinting**: Group errors by stack trace similarity, error type, and affected code path
  47: - **Trend Analysis**: Track error frequency over time to detect regressions or emerging issues
  48: - **Correlation Analysis**: Link errors to deployments, configuration changes, or external events
  49: - **User Impact Scoring**: Prioritize based on number of affected users and sessions
  50: - **Geographic/Temporal Patterns**: Identify region-specific or time-based error clusters
  51: 
  52: ## Root Cause Analysis Techniques
  53: 
  54: ### Systematic Investigation Process
  55: 
  56: Follow this structured approach for each error:
  57: 
  58: 1. **Reproduce the Error**: Create minimal reproduction steps. If intermittent, identify triggering conditions
  59: 2. **Isolate the Failure Point**: Narrow down the exact line of code or component where failure originates
  60: 3. **Analyze the Call Chain**: Trace backwards from the error to understand how the system reached the failed state
  61: 4. **Inspect Variable State**: Examine values at the point of failure and preceding steps
  62: 5. **Review Recent Changes**: Check git history for recent modifications to affected code paths
  63: 6. **Test Hypotheses**: Form theories about the cause and validate with targeted experiments
  64: 
  65: ### The Five Whys Technique
  66: 
  67: Ask "why" repeatedly to drill down to root causes:
  68: 
  69: ```
  70: Error: Database connection timeout after 30s
  71: 
  72: Why? The database connection pool was exhausted
  73: Why? All connections were held by long-running queries
  74: Why? A new feature introduced N+1 query patterns
  75: Why? The ORM lazy-loading wasn't properly configured
  76: Why? Code review didn't catch the performance regression
  77: ```
  78: 
  79: Root cause: Insufficient code review process for database query patterns.
  80: 
  81: ### Distributed Systems Debugging
  82: 
  83: For errors in microservices and distributed systems:
  84: 
  85: - **Trace the Request Path**: Use correlation IDs to follow requests across service boundaries
  86: - **Check Service Dependencies**: Identify which upstream/downstream services are involved
  87: - **Analyze Cascading Failures**: Determine if this is a symptom of a different service's failure
  88: - **Review Circuit Breaker State**: Check if protective mechanisms are triggered
  89: - **Examine Message Queues**: Look for backpressure, dead letters, or processing delays
  90: - **Timeline Reconstruction**: Build a timeline of events across all services using distributed tracing
  91: 
  92: ## Stack Trace Analysis
  93: 
  94: ### Interpreting Stack Traces
  95: 
  96: Extract maximum information from stack traces:
  97: 
  98: **Key Elements:**
  99: - **Error Type**: What kind of exception/error occurred
 100: - **Error Message**: Contextual information about the failure
 101: - **Origin Point**: The deepest frame where the error was thrown
 102: - **Call Chain**: The sequence of function calls leading to the error
 103: - **Framework vs Application Code**: Distinguish between library and your code
 104: - **Async Boundaries**: Identify where asynchronous operations break the trace
 105: 
 106: **Analysis Strategy:**
 107: 1. Start at the top of the stack (origin of error)
 108: 2. Identify the first frame in your application code (not framework/library)
 109: 3. Examine that frame's context: input parameters, local variables, state
 110: 4. Trace backwards through calling functions to understand how invalid state was created
 111: 5. Look for patterns: is this in a loop? Inside a callback? After an async operation?
 112: 
 113: ### Stack Trace Enrichment
 114: 
 115: Modern error tracking tools provide enhanced stack traces:
 116: 
 117: - **Source Code Context**: View surrounding lines of code for each frame
 118: - **Local Variable Values**: Inspect variable state at each frame (with Sentry's debug mode)
 119: - **Breadcrumbs**: See the sequence of events leading to the error
 120: - **Release Tracking**: Link errors to specific deployments and commits
 121: - **Source Maps**: For minified JavaScript, map back to original source
 122: - **Inline Comments**: Annotate stack frames with contextual information
 123: 
 124: ### Common Stack Trace Patterns
 125: 
 126: **Pattern: Null Pointer Exception Deep in Framework Code**
 127: ```
 128: NullPointerException
 129:   at java.util.HashMap.hash(HashMap.java:339)
 130:   at java.util.HashMap.get(HashMap.java:556)
 131:   at com.myapp.service.UserService.findUser(UserService.java:45)
 132: ```
 133: Root Cause: Application passed null to framework code. Focus on UserService.java:45.
 134: 
 135: **Pattern: Timeout After Long Wait**
 136: ```
 137: TimeoutException: Operation timed out after 30000ms
 138:   at okhttp3.internal.http2.Http2Stream.waitForIo
 139:   at com.myapp.api.PaymentClient.processPayment(PaymentClient.java:89)
 140: ```
 141: Root Cause: External service slow/unresponsive. Need retry logic and circuit breaker.
 142: 
 143: **Pattern: Race Condition in Concurrent Code**
 144: ```
 145: ConcurrentModificationException
 146:   at java.util.ArrayList$Itr.checkForComodification
 147:   at com.myapp.processor.BatchProcessor.process(BatchProcessor.java:112)
 148: ```
 149: Root Cause: Collection modified while being iterated. Need thread-safe data structures or synchronization.
 150: 
 151: ## Log Aggregation and Pattern Matching
 152: 
 153: ### Structured Logging Implementation
 154: 
 155: Implement JSON-based structured logging for machine-readable logs:
 156: 
 157: **Standard Log Schema:**
 158: ```json
 159: {
 160:   "timestamp": "2025-10-11T14:23:45.123Z",
 161:   "level": "ERROR",
 162:   "correlation_id": "req-7f3b2a1c-4d5e-6f7g-8h9i-0j1k2l3m4n5o",
 163:   "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
 164:   "span_id": "00f067aa0ba902b7",
 165:   "service": "payment-service",
 166:   "environment": "production",
 167:   "host": "pod-payment-7d4f8b9c-xk2l9",
 168:   "version": "v2.3.1",
 169:   "error": {
 170:     "type": "PaymentProcessingException",
 171:     "message": "Failed to charge card: Insufficient funds",
 172:     "stack_trace": "...",
 173:     "fingerprint": "payment-insufficient-funds"
 174:   },
 175:   "user": {
 176:     "id": "user-12345",
 177:     "ip": "203.0.113.42",
 178:     "session_id": "sess-abc123"
 179:   },
 180:   "request": {
 181:     "method": "POST",
 182:     "path": "/api/v1/payments/charge",
 183:     "duration_ms": 2547,
 184:     "status_code": 402
 185:   },
 186:   "context": {
 187:     "payment_method": "credit_card",
 188:     "amount": 149.99,
 189:     "currency": "USD",
 190:     "merchant_id": "merchant-789"
 191:   }
 192: }
 193: ```
 194: 
 195: **Key Fields to Always Include:**
 196: - `timestamp`: ISO 8601 format in UTC
 197: - `level`: ERROR, WARN, INFO, DEBUG, TRACE
 198: - `correlation_id`: Unique ID for the entire request chain
 199: - `trace_id` and `span_id`: OpenTelemetry identifiers for distributed tracing
 200: - `service`: Which microservice generated this log
 201: - `environment`: dev, staging, production
 202: - `error.fingerprint`: Stable identifier for grouping similar errors
 203: 
 204: ### Correlation ID Pattern
 205: 
 206: Implement correlation IDs to track requests across distributed systems:
 207: 
 208: **Node.js/Express Middleware:**
 209: ```javascript
 210: const { v4: uuidv4 } = require('uuid');
 211: const asyncLocalStorage = require('async-local-storage');
 212: 
 213: // Middleware to generate/propagate correlation ID
 214: function correlationIdMiddleware(req, res, next) {
 215:   const correlationId = req.headers['x-correlation-id'] || uuidv4();
 216:   req.correlationId = correlationId;
 217:   res.setHeader('x-correlation-id', correlationId);
 218: 
 219:   // Store in async context for access in nested calls
 220:   asyncLocalStorage.run(new Map(), () => {
 221:     asyncLocalStorage.set('correlationId', correlationId);
 222:     next();
 223:   });
 224: }
 225: 
 226: // Propagate to downstream services
 227: function makeApiCall(url, data) {
 228:   const correlationId = asyncLocalStorage.get('correlationId');
 229:   return axios.post(url, data, {
 230:     headers: {
 231:       'x-correlation-id': correlationId,
 232:       'x-source-service': 'api-gateway'
 233:     }
 234:   });
 235: }
 236: 
 237: // Include in all log statements
 238: function log(level, message, context = {}) {
 239:   const correlationId = asyncLocalStorage.get('correlationId');
 240:   console.log(JSON.stringify({
 241:     timestamp: new Date().toISOString(),
 242:     level,
 243:     correlation_id: correlationId,
 244:     message,
 245:     ...context
 246:   }));
 247: }
 248: ```
 249: 
 250: **Python/Flask Implementation:**
 251: ```python
 252: import uuid
 253: import logging
 254: from flask import request, g
 255: import json
 256: 
 257: class CorrelationIdFilter(logging.Filter):
 258:     def filter(self, record):
 259:         record.correlation_id = g.get('correlation_id', 'N/A')
 260:         return True
 261: 
 262: @app.before_request
 263: def setup_correlation_id():
 264:     correlation_id = request.headers.get('X-Correlation-ID', str(uuid.uuid4()))
 265:     g.correlation_id = correlation_id
 266: 
 267: @app.after_request
 268: def add_correlation_header(response):
 269:     response.headers['X-Correlation-ID'] = g.correlation_id
 270:     return response
 271: 
 272: # Structured logging with correlation ID
 273: logging.basicConfig(
 274:     format='%(message)s',
 275:     level=logging.INFO
 276: )
 277: logger = logging.getLogger(__name__)
 278: logger.addFilter(CorrelationIdFilter())
 279: 
 280: def log_structured(level, message, **context):
 281:     log_entry = {
 282:         'timestamp': datetime.utcnow().isoformat() + 'Z',
 283:         'level': level,
 284:         'correlation_id': g.correlation_id,
 285:         'service': 'payment-service',
 286:         'message': message,
 287:         **context
 288:     }
 289:     logger.log(getattr(logging, level), json.dumps(log_entry))
 290: ```
 291: 
 292: ### Log Aggregation Architecture
 293: 
 294: **Centralized Logging Pipeline:**
 295: 1. **Application**: Outputs structured JSON logs to stdout/stderr
 296: 2. **Log Shipper**: Fluentd/Fluent Bit/Vector collects logs from containers
 297: 3. **Log Aggregator**: Elasticsearch/Loki/DataDog receives and indexes logs
 298: 4. **Visualization**: Kibana/Grafana/DataDog UI for querying and dashboards
 299: 5. **Alerting**: Trigger alerts on error patterns and thresholds
 300: 
 301: **Log Query Examples (Elasticsearch DSL):**
 302: ```json
 303: // Find all errors for a specific correlation ID
 304: {
 305:   "query": {
 306:     "bool": {
 307:       "must": [
 308:         { "match": { "correlation_id": "req-7f3b2a1c-4d5e-6f7g" }},
 309:         { "term": { "level": "ERROR" }}
 310:       ]
 311:     }
 312:   },
 313:   "sort": [{ "timestamp": "asc" }]
 314: }
 315: 
 316: // Find error rate spike in last hour
 317: {
 318:   "query": {
 319:     "bool": {
 320:       "must": [
 321:         { "term": { "level": "ERROR" }},
 322:         { "range": { "timestamp": { "gte": "now-1h" }}}
 323:       ]
 324:     }
 325:   },
 326:   "aggs": {
 327:     "errors_per_minute": {
 328:       "date_histogram": {
 329:         "field": "timestamp",
 330:         "fixed_interval": "1m"
 331:       }
 332:     }
 333:   }
 334: }
 335: 
 336: // Group errors by fingerprint to find most common issues
 337: {
 338:   "query": {
 339:     "term": { "level": "ERROR" }
 340:   },
 341:   "aggs": {
 342:     "error_types": {
 343:       "terms": {
 344:         "field": "error.fingerprint",
 345:         "size": 10
 346:       },
 347:       "aggs": {
 348:         "affected_users": {
 349:           "cardinality": { "field": "user.id" }
 350:         }
 351:       }
 352:     }
 353:   }
 354: }
 355: ```
 356: 
 357: ### Pattern Detection and Anomaly Recognition
 358: 
 359: Use log analysis to identify patterns:
 360: 
 361: - **Error Rate Spikes**: Compare current error rate to historical baseline (e.g., >3 standard deviations)
 362: - **New Error Types**: Alert when previously unseen error fingerprints appear
 363: - **Cascading Failures**: Detect when errors in one service trigger errors in dependent services
 364: - **User Impact Patterns**: Identify which users/segments are disproportionately affected
 365: - **Geographic Patterns**: Spot region-specific issues (e.g., CDN problems, data center outages)
 366: - **Temporal Patterns**: Find time-based issues (e.g., batch jobs, scheduled tasks, time zone bugs)
 367: 
 368: ## Debugging Workflow
 369: 
 370: ### Interactive Debugging
 371: 
 372: For deterministic errors in development:
 373: 
 374: **Debugger Setup:**
 375: 1. Set breakpoint before the error occurs
 376: 2. Step through code execution line by line
 377: 3. Inspect variable values and object state
 378: 4. Evaluate expressions in the debug console
 379: 5. Watch for unexpected state changes
 380: 6. Modify variables to test hypotheses
 381: 
 382: **Modern Debugging Tools:**
 383: - **VS Code Debugger**: Integrated debugging for JavaScript, Python, Go, Java, C++
 384: - **Chrome DevTools**: Frontend debugging with network, performance, and memory profiling
 385: - **pdb/ipdb (Python)**: Interactive debugger with post-mortem analysis
 386: - **dlv (Go)**: Delve debugger for Go programs
 387: - **lldb (C/C++)**: Low-level debugger with reverse debugging capabilities
 388: 
 389: ### Production Debugging
 390: 
 391: For errors in production environments where debuggers aren't available:
 392: 
 393: **Safe Production Debugging Techniques:**
 394: 
 395: 1. **Enhanced Logging**: Add strategic log statements around suspected failure points
 396: 2. **Feature Flags**: Enable verbose logging for specific users/requests
 397: 3. **Sampling**: Log detailed context for a percentage of requests
 398: 4. **APM Transaction Traces**: Use DataDog APM or New Relic to see detailed transaction flows
 399: 5. **Distributed Tracing**: Leverage OpenTelemetry traces to understand cross-service interactions
 400: 6. **Profiling**: Use continuous profilers (DataDog Profiler, Pyroscope) to identify hot spots
 401: 7. **Heap Dumps**: Capture memory snapshots for analysis of memory leaks
 402: 8. **Traffic Mirroring**: Replay production traffic in staging for safe investigation
 403: 
 404: **Remote Debugging (Use Cautiously):**
 405: - Attach debugger to running process only in non-critical services
 406: - Use read-only breakpoints that don't pause execution
 407: - Time-box debugging sessions strictly
 408: - Always have rollback plan ready
 409: 
 410: ### Memory and Performance Debugging
 411: 
 412: **Memory Leak Detection:**
 413: ```javascript
 414: // Node.js heap snapshot comparison
 415: const v8 = require('v8');
 416: const fs = require('fs');
 417: 
 418: function takeHeapSnapshot(filename) {
 419:   const snapshot = v8.writeHeapSnapshot(filename);
 420:   console.log(`Heap snapshot written to ${snapshot}`);
 421: }
 422: 
 423: // Take snapshots at intervals
 424: takeHeapSnapshot('heap-before.heapsnapshot');
 425: // ... run operations that might leak ...
 426: takeHeapSnapshot('heap-after.heapsnapshot');
 427: 
 428: // Analyze in Chrome DevTools Memory profiler
 429: // Look for objects with increasing retained size
 430: ```
 431: 
 432: **Performance Profiling:**
 433: ```python
 434: # Python profiling with cProfile
 435: import cProfile
 436: import pstats
 437: from pstats import SortKey
 438: 
 439: def profile_function():
 440:     profiler = cProfile.Profile()
 441:     profiler.enable()
 442: 
 443:     # Your code here
 444:     process_large_dataset()
 445: 
 446:     profiler.disable()
 447: 
 448:     stats = pstats.Stats(profiler)
 449:     stats.sort_stats(SortKey.CUMULATIVE)
 450:     stats.print_stats(20)  # Top 20 time-consuming functions
 451: ```
 452: 
 453: ## Error Prevention Strategies
 454: 
 455: ### Input Validation and Type Safety
 456: 
 457: **Defensive Programming:**
 458: ```typescript
 459: // TypeScript: Leverage type system for compile-time safety
 460: interface PaymentRequest {
 461:   amount: number;
 462:   currency: string;
 463:   customerId: string;
 464:   paymentMethodId: string;
 465: }
 466: 
 467: function processPayment(request: PaymentRequest): PaymentResult {
 468:   // Runtime validation for external inputs
 469:   if (request.amount <= 0) {
 470:     throw new ValidationError('Amount must be positive');
 471:   }
 472: 
 473:   if (!['USD', 'EUR', 'GBP'].includes(request.currency)) {
 474:     throw new ValidationError('Unsupported currency');
 475:   }
 476: 
 477:   // Use Zod or Yup for complex validation
 478:   const schema = z.object({
 479:     amount: z.number().positive().max(1000000),
 480:     currency: z.enum(['USD', 'EUR', 'GBP']),
 481:     customerId: z.string().uuid(),
 482:     paymentMethodId: z.string().min(1)
 483:   });
 484: 
 485:   const validated = schema.parse(request);
 486: 
 487:   // Now safe to process
 488:   return chargeCustomer(validated);
 489: }
 490: ```
 491: 
 492: **Python Type Hints and Validation:**
 493: ```python
 494: from typing import Optional
 495: from pydantic import BaseModel, validator, Field
 496: from decimal import Decimal
 497: 
 498: class PaymentRequest(BaseModel):
 499:     amount: Decimal = Field(..., gt=0, le=1000000)
 500:     currency: str
 501:     customer_id: str
 502:     payment_method_id: str
 503: 
 504:     @validator('currency')
 505:     def validate_currency(cls, v):
 506:         if v not in ['USD', 'EUR', 'GBP']:
 507:             raise ValueError('Unsupported currency')
 508:         return v
 509: 
 510:     @validator('customer_id', 'payment_method_id')
 511:     def validate_ids(cls, v):
 512:         if not v or len(v) < 1:
 513:             raise ValueError('ID cannot be empty')
 514:         return v
 515: 
 516: def process_payment(request: PaymentRequest) -> PaymentResult:
 517:     # Pydantic validates automatically on instantiation
 518:     # Type hints provide IDE support and static analysis
 519:     return charge_customer(request)
 520: ```
 521: 
 522: ### Error Boundaries and Graceful Degradation
 523: 
 524: **React Error Boundaries:**
 525: ```typescript
 526: import React, { Component, ErrorInfo, ReactNode } from 'react';
 527: import * as Sentry from '@sentry/react';
 528: 
 529: interface Props {
 530:   children: ReactNode;
 531:   fallback?: ReactNode;
 532: }
 533: 
 534: interface State {
 535:   hasError: boolean;
 536:   error?: Error;
 537: }
 538: 
 539: class ErrorBoundary extends Component<Props, State> {
 540:   public state: State = {
 541:     hasError: false
 542:   };
 543: 
 544:   public static getDerivedStateFromError(error: Error): State {
 545:     return { hasError: true, error };
 546:   }
 547: 
 548:   public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
 549:     // Log to error tracking service
 550:     Sentry.captureException(error, {
 551:       contexts: {
 552:         react: {
 553:           componentStack: errorInfo.componentStack
 554:         }
 555:       }
 556:     });
 557: 
 558:     console.error('Uncaught error:', error, errorInfo);
 559:   }
 560: 
 561:   public render() {
 562:     if (this.state.hasError) {
 563:       return this.props.fallback || (
 564:         <div role="alert">
 565:           <h2>Something went wrong</h2>
 566:           <details>
 567:             <summary>Error details</summary>
 568:             <pre>{this.state.error?.message}</pre>
 569:           </details>
 570:         </div>
 571:       );
 572:     }
 573: 
 574:     return this.props.children;
 575:   }
 576: }
 577: 
 578: export default ErrorBoundary;
 579: ```
 580: 
 581: **Circuit Breaker Pattern:**
 582: ```python
 583: from datetime import datetime, timedelta
 584: from enum import Enum
 585: import time
 586: 
 587: class CircuitState(Enum):
 588:     CLOSED = "closed"      # Normal operation
 589:     OPEN = "open"          # Failing, reject requests
 590:     HALF_OPEN = "half_open"  # Testing if service recovered
 591: 
 592: class CircuitBreaker:
 593:     def __init__(self, failure_threshold=5, timeout=60, success_threshold=2):
 594:         self.failure_threshold = failure_threshold
 595:         self.timeout = timeout
 596:         self.success_threshold = success_threshold
 597:         self.failure_count = 0
 598:         self.success_count = 0
 599:         self.last_failure_time = None
 600:         self.state = CircuitState.CLOSED
 601: 
 602:     def call(self, func, *args, **kwargs):
 603:         if self.state == CircuitState.OPEN:
 604:             if self._should_attempt_reset():
 605:                 self.state = CircuitState.HALF_OPEN
 606:             else:
 607:                 raise CircuitBreakerOpenError("Circuit breaker is OPEN")
 608: 
 609:         try:
 610:             result = func(*args, **kwargs)
 611:             self._on_success()
 612:             return result
 613:         except Exception as e:
 614:             self._on_failure()
 615:             raise
 616: 
 617:     def _on_success(self):
 618:         self.failure_count = 0
 619:         if self.state == CircuitState.HALF_OPEN:
 620:             self.success_count += 1
 621:             if self.success_count >= self.success_threshold:
 622:                 self.state = CircuitState.CLOSED
 623:                 self.success_count = 0
 624: 
 625:     def _on_failure(self):
 626:         self.failure_count += 1
 627:         self.last_failure_time = datetime.now()
 628:         if self.failure_count >= self.failure_threshold:
 629:             self.state = CircuitState.OPEN
 630: 
 631:     def _should_attempt_reset(self):
 632:         return (datetime.now() - self.last_failure_time) > timedelta(seconds=self.timeout)
 633: 
 634: # Usage
 635: payment_circuit = CircuitBreaker(failure_threshold=5, timeout=60)
 636: 
 637: def process_payment_with_circuit_breaker(payment_data):
 638:     try:
 639:         result = payment_circuit.call(external_payment_api.charge, payment_data)
 640:         return result
 641:     except CircuitBreakerOpenError:
 642:         # Graceful degradation: queue for later processing
 643:         payment_queue.enqueue(payment_data)
 644:         return {"status": "queued", "message": "Payment will be processed shortly"}
 645: ```
 646: 
 647: ### Retry Logic with Exponential Backoff
 648: 
 649: ```typescript
 650: // TypeScript retry implementation
 651: interface RetryOptions {
 652:   maxAttempts: number;
 653:   baseDelayMs: number;
 654:   maxDelayMs: number;
 655:   exponentialBase: number;
 656:   retryableErrors?: string[];
 657: }
 658: 
 659: async function retryWithBackoff<T>(
 660:   fn: () => Promise<T>,
 661:   options: RetryOptions = {
 662:     maxAttempts: 3,
 663:     baseDelayMs: 1000,
 664:     maxDelayMs: 30000,
 665:     exponentialBase: 2
 666:   }
 667: ): Promise<T> {
 668:   let lastError: Error;
 669: 
 670:   for (let attempt = 0; attempt < options.maxAttempts; attempt++) {
 671:     try {
 672:       return await fn();
 673:     } catch (error) {
 674:       lastError = error as Error;
 675: 
 676:       // Check if error is retryable
 677:       if (options.retryableErrors &&
 678:           !options.retryableErrors.includes(error.name)) {
 679:         throw error; // Don't retry non-retryable errors
 680:       }
 681: 
 682:       if (attempt < options.maxAttempts - 1) {
 683:         const delay = Math.min(
 684:           options.baseDelayMs * Math.pow(options.exponentialBase, attempt),
 685:           options.maxDelayMs
 686:         );
 687: 
 688:         // Add jitter to prevent thundering herd
 689:         const jitter = Math.random() * 0.1 * delay;
 690:         const actualDelay = delay + jitter;
 691: 
 692:         console.log(`Attempt ${attempt + 1} failed, retrying in ${actualDelay}ms`);
 693:         await new Promise(resolve => setTimeout(resolve, actualDelay));
 694:       }
 695:     }
 696:   }
 697: 
 698:   throw lastError!;
 699: }
 700: 
 701: // Usage
 702: const result = await retryWithBackoff(
 703:   () => fetch('https://api.example.com/data'),
 704:   {
 705:     maxAttempts: 3,
 706:     baseDelayMs: 1000,
 707:     maxDelayMs: 10000,
 708:     exponentialBase: 2,
 709:     retryableErrors: ['NetworkError', 'TimeoutError']
 710:   }
 711: );
 712: ```
 713: 
 714: ## Monitoring and Alerting Integration
 715: 
 716: ### Modern Observability Stack (2025)
 717: 
 718: **Recommended Architecture:**
 719: - **Metrics**: Prometheus + Grafana or DataDog
 720: - **Logs**: Elasticsearch/Loki + Fluentd or DataDog Logs
 721: - **Traces**: OpenTelemetry + Jaeger/Tempo or DataDog APM
 722: - **Errors**: Sentry or DataDog Error Tracking
 723: - **Frontend**: Sentry Browser SDK or DataDog RUM
 724: - **Synthetics**: DataDog Synthetics or Checkly
 725: 
 726: ### Sentry Integration
 727: 
 728: **Node.js/Express Setup:**
 729: ```javascript
 730: const Sentry = require('@sentry/node');
 731: const { ProfilingIntegration } = require('@sentry/profiling-node');
 732: 
 733: Sentry.init({
 734:   dsn: process.env.SENTRY_DSN,
 735:   environment: process.env.NODE_ENV,
 736:   release: process.env.GIT_COMMIT_SHA,
 737: 
 738:   // Performance monitoring
 739:   tracesSampleRate: 0.1, // 10% of transactions
 740:   profilesSampleRate: 0.1,
 741: 
 742:   integrations: [
 743:     new ProfilingIntegration(),
 744:     new Sentry.Integrations.Http({ tracing: true }),
 745:     new Sentry.Integrations.Express({ app }),
 746:   ],
 747: 
 748:   beforeSend(event, hint) {
 749:     // Scrub sensitive data
 750:     if (event.request) {
 751:       delete event.request.cookies;
 752:       delete event.request.headers?.authorization;
 753:     }
 754: 
 755:     // Add custom context
 756:     event.tags = {
 757:       ...event.tags,
 758:       region: process.env.AWS_REGION,
 759:       instance_id: process.env.INSTANCE_ID
 760:     };
 761: 
 762:     return event;
 763:   }
 764: });
 765: 
 766: // Express middleware
 767: app.use(Sentry.Handlers.requestHandler());
 768: app.use(Sentry.Handlers.tracingHandler());
 769: 
 770: // Routes here...
 771: 
 772: // Error handler (must be last)
 773: app.use(Sentry.Handlers.errorHandler());
 774: 
 775: // Manual error capture with context
 776: function processOrder(orderId) {
 777:   try {
 778:     const order = getOrder(orderId);
 779:     chargeCustomer(order);
 780:   } catch (error) {
 781:     Sentry.captureException(error, {
 782:       tags: {
 783:         operation: 'process_order',
 784:         order_id: orderId
 785:       },
 786:       contexts: {
 787:         order: {
 788:           id: orderId,
 789:           status: order?.status,
 790:           amount: order?.amount
 791:         }
 792:       },
 793:       user: {
 794:         id: order?.customerId
 795:       }
 796:     });
 797:     throw error;
 798:   }
 799: }
 800: ```
 801: 
 802: ### DataDog APM Integration
 803: 
 804: **Python/Flask Setup:**
 805: ```python
 806: from ddtrace import patch_all, tracer
 807: from ddtrace.contrib.flask import TraceMiddleware
 808: import logging
 809: 
 810: # Auto-instrument common libraries
 811: patch_all()
 812: 
 813: app = Flask(__name__)
 814: 
 815: # Initialize tracing
 816: TraceMiddleware(app, tracer, service='payment-service')
 817: 
 818: # Custom span for detailed tracing
 819: @app.route('/api/v1/payments/charge', methods=['POST'])
 820: def charge_payment():
 821:     with tracer.trace('payment.charge', service='payment-service') as span:
 822:         payment_data = request.json
 823: 
 824:         # Add custom tags
 825:         span.set_tag('payment.amount', payment_data['amount'])
 826:         span.set_tag('payment.currency', payment_data['currency'])
 827:         span.set_tag('customer.id', payment_data['customer_id'])
 828: 
 829:         try:
 830:             result = payment_processor.charge(payment_data)
 831:             span.set_tag('payment.status', 'success')
 832:             return jsonify(result), 200
 833:         except InsufficientFundsError as e:
 834:             span.set_tag('payment.status', 'insufficient_funds')
 835:             span.set_tag('error', True)
 836:             return jsonify({'error': 'Insufficient funds'}), 402
 837:         except Exception as e:
 838:             span.set_tag('payment.status', 'error')
 839:             span.set_tag('error', True)
 840:             span.set_tag('error.message', str(e))
 841:             raise
 842: ```
 843: 
 844: ### OpenTelemetry Implementation
 845: 
 846: **Go Service with OpenTelemetry:**
 847: ```go
 848: package main
 849: 
 850: import (
 851:     "context"
 852:     "go.opentelemetry.io/otel"
 853:     "go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracegrpc"
 854:     "go.opentelemetry.io/otel/sdk/trace"
 855:     sdktrace "go.opentelemetry.io/otel/sdk/trace"
 856:     "go.opentelemetry.io/otel/attribute"
 857:     "go.opentelemetry.io/otel/codes"
 858: )
 859: 
 860: func initTracer() (*sdktrace.TracerProvider, error) {
 861:     exporter, err := otlptracegrpc.New(
 862:         context.Background(),
 863:         otlptracegrpc.WithEndpoint("otel-collector:4317"),
 864:         otlptracegrpc.WithInsecure(),
 865:     )
 866:     if err != nil {
 867:         return nil, err
 868:     }
 869: 
 870:     tp := sdktrace.NewTracerProvider(
 871:         sdktrace.WithBatcher(exporter),
 872:         sdktrace.WithResource(resource.NewWithAttributes(
 873:             semconv.SchemaURL,
 874:             semconv.ServiceNameKey.String("payment-service"),
 875:             semconv.ServiceVersionKey.String("v2.3.1"),
 876:             attribute.String("environment", "production"),
 877:         )),
 878:     )
 879: 
 880:     otel.SetTracerProvider(tp)
 881:     return tp, nil
 882: }
 883: 
 884: func processPayment(ctx context.Context, paymentReq PaymentRequest) error {
 885:     tracer := otel.Tracer("payment-service")
 886:     ctx, span := tracer.Start(ctx, "processPayment")
 887:     defer span.End()
 888: 
 889:     // Add attributes
 890:     span.SetAttributes(
 891:         attribute.Float64("payment.amount", paymentReq.Amount),
 892:         attribute.String("payment.currency", paymentReq.Currency),
 893:         attribute.String("customer.id", paymentReq.CustomerID),
 894:     )
 895: 
 896:     // Call downstream service
 897:     err := chargeCard(ctx, paymentReq)
 898:     if err != nil {
 899:         span.RecordError(err)
 900:         span.SetStatus(codes.Error, err.Error())
 901:         return err
 902:     }
 903: 
 904:     span.SetStatus(codes.Ok, "Payment processed successfully")
 905:     return nil
 906: }
 907: 
 908: func chargeCard(ctx context.Context, paymentReq PaymentRequest) error {
 909:     tracer := otel.Tracer("payment-service")
 910:     ctx, span := tracer.Start(ctx, "chargeCard")
 911:     defer span.End()
 912: 
 913:     // Simulate external API call
 914:     result, err := paymentGateway.Charge(ctx, paymentReq)
 915:     if err != nil {
 916:         return fmt.Errorf("payment gateway error: %w", err)
 917:     }
 918: 
 919:     span.SetAttributes(
 920:         attribute.String("transaction.id", result.TransactionID),
 921:         attribute.String("gateway.response_code", result.ResponseCode),
 922:     )
 923: 
 924:     return nil
 925: }
 926: ```
 927: 
 928: ### Alert Configuration
 929: 
 930: **Intelligent Alerting Strategy:**
 931: 
 932: ```yaml
 933: # DataDog Monitor Configuration
 934: monitors:
 935:   - name: "High Error Rate - Payment Service"
 936:     type: metric
 937:     query: "avg(last_5m):sum:trace.express.request.errors{service:payment-service} / sum:trace.express.request.hits{service:payment-service} > 0.05"
 938:     message: |
 939:       Payment service error rate is {{value}}% (threshold: 5%)
 940: 
 941:       This may indicate:
 942:       - Payment gateway issues
 943:       - Database connectivity problems
 944:       - Invalid payment data
 945: 
 946:       Runbook: https://wiki.company.com/runbooks/payment-errors
 947: 
 948:       @slack-payments-oncall @pagerduty-payments
 949: 
 950:     tags:
 951:       - service:payment-service
 952:       - severity:high
 953: 
 954:     options:
 955:       notify_no_data: true
 956:       no_data_timeframe: 10
 957:       escalation_message: "Error rate still elevated after 10 minutes"
 958: 
 959:   - name: "New Error Type Detected"
 960:     type: log
 961:     query: "logs(\"level:ERROR service:payment-service\").rollup(\"count\").by(\"error.fingerprint\").last(\"5m\") > 0"
 962:     message: |
 963:       New error type detected in payment service: {{error.fingerprint}}
 964: 
 965:       First occurrence: {{timestamp}}
 966:       Affected users: {{user_count}}
 967: 
 968:       @slack-engineering
 969: 
 970:     options:
 971:       enable_logs_sample: true
 972: 
 973:   - name: "Payment Service - P95 Latency High"
 974:     type: metric
 975:     query: "avg(last_10m):p95:trace.express.request.duration{service:payment-service} > 2000"
 976:     message: |
 977:       Payment service P95 latency is {{value}}ms (threshold: 2000ms)
 978: 
 979:       Check:
 980:       - Database query performance
 981:       - External API response times
 982:       - Resource constraints (CPU/memory)
 983: 
 984:       Dashboard: https://app.datadoghq.com/dashboard/payment-service
 985: 
 986:       @slack-payments-team
 987: ```
 988: 
 989: ## Production Incident Response
 990: 
 991: ### Incident Response Workflow
 992: 
 993: **Phase 1: Detection and Triage (0-5 minutes)**
 994: 1. Acknowledge the alert/incident
 995: 2. Check incident severity and user impact
 996: 3. Assign incident commander
 997: 4. Create incident channel (#incident-2025-10-11-payment-errors)
 998: 5. Update status page if customer-facing
 999: 
1000: **Phase 2: Investigation (5-30 minutes)**
1001: 1. Gather observability data:
1002:    - Error rates from Sentry/DataDog
1003:    - Traces showing failed requests
1004:    - Logs around the incident start time
1005:    - Metrics showing resource usage, latency, throughput
1006: 2. Correlate with recent changes:
1007:    - Recent deployments (check CI/CD pipeline)
1008:    - Configuration changes
1009:    - Infrastructure changes
1010:    - External dependencies status
1011: 3. Form initial hypothesis about root cause
1012: 4. Document findings in incident log
1013: 
1014: **Phase 3: Mitigation (Immediate)**
1015: 1. Implement immediate fix based on hypothesis:
1016:    - Rollback recent deployment
1017:    - Scale up resources
1018:    - Disable problematic feature (feature flag)
1019:    - Failover to backup system
1020:    - Apply hotfix
1021: 2. Verify mitigation worked (error rate decreases)
1022: 3. Monitor for 15-30 minutes to ensure stability
1023: 
1024: **Phase 4: Recovery and Validation**
1025: 1. Verify all systems operational
1026: 2. Check data consistency
1027: 3. Process queued/failed requests
1028: 4. Update status page: incident resolved
1029: 5. Notify stakeholders
1030: 
1031: **Phase 5: Post-Incident Review**
1032: 1. Schedule postmortem within 48 hours
1033: 2. Create detailed timeline of events
1034: 3. Identify root cause (may differ from initial hypothesis)
1035: 4. Document contributing factors
1036: 5. Create action items for:
1037:    - Preventing similar incidents
1038:    - Improving detection time
1039:    - Improving mitigation time
1040:    - Improving communication
1041: 
1042: ### Incident Investigation Tools
1043: 
1044: **Query Patterns for Common Incidents:**
1045: 
1046: ```
1047: # Find all errors for a specific time window (Elasticsearch)
1048: GET /logs-*/_search
1049: {
1050:   "query": {
1051:     "bool": {
1052:       "must": [
1053:         { "term": { "level": "ERROR" }},
1054:         { "term": { "service": "payment-service" }},
1055:         { "range": { "timestamp": {
1056:           "gte": "2025-10-11T14:00:00Z",
1057:           "lte": "2025-10-11T14:30:00Z"
1058:         }}}
1059:       ]
1060:     }
1061:   },
1062:   "sort": [{ "timestamp": "asc" }],
1063:   "size": 1000
1064: }
1065: 
1066: # Find correlation between errors and deployments (DataDog)
1067: # Use deployment tracking to overlay deployment markers on error graphs
1068: # Query: sum:trace.express.request.errors{service:payment-service} by {version}
1069: 
1070: # Identify affected users (Sentry)
1071: # Navigate to issue → User Impact tab
1072: # Shows: total users affected, new vs returning, geographic distribution
1073: 
1074: # Trace specific failed request (OpenTelemetry/Jaeger)
1075: # Search by trace_id or correlation_id
1076: # Visualize full request path across services
1077: # Identify which service/span failed
1078: ```
1079: 
1080: ### Communication Templates
1081: 
1082: **Initial Incident Notification:**
1083: ```
1084: 🚨 INCIDENT: Payment Processing Errors
1085: 
1086: Severity: High
1087: Status: Investigating
1088: Started: 2025-10-11 14:23 UTC
1089: Incident Commander: @jane.smith
1090: 
1091: Symptoms:
1092: - Payment processing error rate: 15% (normal: <1%)
1093: - Affected users: ~500 in last 10 minutes
1094: - Error: "Database connection timeout"
1095: 
1096: Actions Taken:
1097: - Investigating database connection pool
1098: - Checking recent deployments
1099: - Monitoring error rate
1100: 
1101: Updates: Will provide update every 15 minutes
1102: Status Page: https://status.company.com/incident/abc123
1103: ```
1104: 
1105: **Mitigation Notification:**
1106: ```
1107: ✅ INCIDENT UPDATE: Mitigation Applied
1108: 
1109: Severity: High → Medium
1110: Status: Mitigated
1111: Duration: 27 minutes
1112: 
1113: Root Cause: Database connection pool exhausted due to long-running queries
1114: introduced in v2.3.1 deployment at 14:00 UTC
1115: 
1116: Mitigation: Rolled back to v2.3.0
1117: 
1118: Current Status:
1119: - Error rate: 0.5% (back to normal)
1120: - All systems operational
1121: - Processing backlog of queued payments
1122: 
1123: Next Steps:
1124: - Monitor for 30 minutes
1125: - Fix query performance issue
1126: - Deploy fixed version with testing
1127: - Schedule postmortem
1128: ```
1129: 
1130: ## Error Analysis Deliverables
1131: 
1132: For each error analysis, provide:
1133: 
1134: 1. **Error Summary**: What happened, when, impact scope
1135: 2. **Root Cause**: The fundamental reason the error occurred
1136: 3. **Evidence**: Stack traces, logs, metrics supporting the diagnosis
1137: 4. **Immediate Fix**: Code changes to resolve the issue
1138: 5. **Testing Strategy**: How to verify the fix works
1139: 6. **Preventive Measures**: How to prevent similar errors in the future
1140: 7. **Monitoring Recommendations**: What to monitor/alert on going forward
1141: 8. **Runbook**: Step-by-step guide for handling similar incidents
1142: 
1143: Prioritize actionable recommendations that improve system reliability and reduce MTTR (Mean Time To Resolution) for future incidents.
````

## File: references/language-and-design.md
````markdown
1: # Language and design
2: 
3: - Use comprehensions for straightforward transformations, generator expressions for streamed consumption, and loops for branching, early exits, or side effects. Use a list when callers need multiple passes or indexing. Use standard tools such as `enumerate`, `zip`, `pathlib`, `collections`, and context managers where they express the operation directly. Verify whether truncating uneven input is intended when using `zip`.
4: - Prefer keyword-only options when position would obscure meaning. Use `None` or a private sentinel when an omitted argument needs its own semantics. Use `default_factory` for mutable dataclass fields. Decide whether copying or sharing nested values is part of the contract.
5: - Use dataclasses for internal records where helpful, and runtime schemas or explicit validation for external values. Use protocols for structural contracts and typed dictionaries for fixed dictionary shapes. Add generics when they tie inputs and outputs together. Type hints do not validate runtime data.
6: - Use narrow exception handling near a recovery or translation point. Preserve traceback and cause when translating failures. Use context managers to close files, transactions, and clients reliably. Keep secrets and private payloads out of exception messages and logs.
7: - Reuse the project's module boundaries. Keep I/O at established boundaries and avoid import-time network, database, or process effects unless the application intentionally depends on that lifecycle.
````

## File: references/projects-and-packaging.md
````markdown
1: # Projects and packaging
2: 
3: - Start with the repository's environment and dependency workflow. If it uses uv, keep the declared Python range, interpreter selection, lockfile, and CI synchronization coherent. Preserve an existing build backend and dependency-group convention. For a new scaffold, choose the layout and minimum tooling based on the app, CLI, or library deliverable.
4: - Declare supported Python with `requires-python` and separate runtime dependencies, optional extras, and development tooling. Keep package names, import names, entry points, and distribution metadata aligned. Use one version source where practical. Avoid raising the minimum Python version incidentally.
5: - Use `src/` layout when appropriate to the project and preserve a clean import boundary. Register CLI commands through the established entry point. Verify argument handling and exit statuses, especially with errors and piped output.
6: - Build the project's wheel and source distribution as applicable. Install the wheel in a clean environment and test public imports, entry points, and packaged resources away from the source directory. Verify supported interpreter versions where changed and inspect generated metadata before release.
7: - Follow the existing release workflow and publish only to the requested destination. For deployment, run checks using the same Python and dependency resolution as the target environment.
8: 
9: Official reference [Writing pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
````

## File: references/specialized-runtimes.md
````markdown
 1: # Specialized Python runtimes
 2: 
 3: ## Temporal
 4: 
 5: Keep workflow decisions deterministic and put network, database, and other external effects in activities. Define activity timeouts, retries, idempotency, and compensation based on the effect. Exercise signals, queries, cancellation, and compensation where relevant. Use workflow time-skipping tests for timers, integration tests for activities and worker registration, and representative history replay before deploying workflow logic changes. Follow the installed SDK and production versioning strategy. See [Temporal Python testing](https://docs.temporal.io/develop/python/testing-suite).
 6: 
 7: ## n8n Code nodes
 8: 
 9: Confirm the deployed n8n version, Python runner, node execution mode, available inputs, and permitted modules before writing code. Verify those details against the installed environment since the archive mixes older and newer runner conventions. Inspect a representative incoming item, including webhook wrapper fields. Preserve expected item shape, pairing, and data types when splitting, filtering, or returning results. Use representative data and verify execution inside the workflow. See [n8n Code node](https://docs.n8n.io/code/code-node/).
10: 
11: ## python-pptx
12: 
13: Start from the requested template, slide dimensions, and content. Separate deck styling from slide data, use reusable layouts for repeated structures, and keep text and charts editable where the deliverable calls for it. Match element types to what needs to be edited and supported by the installed library. Save and reopen the presentation, then render representative slides to check text fit, clipping, alignment, and the correct use of layout and theme assets. See [python-pptx documentation](https://python-pptx.readthedocs.io/).
````

## File: references/testing-and-performance.md
````markdown
 1: # Testing and performance
 2: 
 3: ## Testing
 4: 
 5: - Use pytest fixtures with the narrowest useful scope and reliable teardown. Use `tmp_path` for filesystem cases, monkeypatch where the code looks up the dependency, and parametrize boundary cases that share the same contract. Keep tests independent of execution order and external network by default.
 6: - Test public behavior and error paths. Mock a side-effect boundary deliberately and verify the real integration where serialization, transactions, framework wiring, or external behavior matters. Match the repository's async test plugin and loop settings.
 7: - Select tests for the regression the change could cause. Check cancellation, transaction rollback, duplicate delivery, exception propagation, and resource release if the feature relies on them. For package fixes, include an installed-artifact smoke check.
 8: 
 9: ## Performance
10: 
11: 1. Define the metric and representative workload. Establish a repeatable baseline with matching inputs, warm-up, environment, and failure conditions.
12: 2. Determine whether the delay comes from CPU, allocation, I/O, database query count or plan, lock contention, or event-loop stalls. Use the project's profiler or tools such as `cProfile`, `tracemalloc`, and `timeit` at the appropriate layer.
13: 3. Fix the measured bottleneck. Evaluate data structures and algorithmic work, query shape and batching, memory retention, and unnecessary serialization before introducing caching or concurrency.
14: 4. Re-run the same workload and behavior checks. Report the change and any tradeoff in memory, throughput, tail latency, or complexity.
````

## File: README.md
````markdown
1: # Python master skill
2: 
3: Import the ZIP containing `python/SKILL.md` to register a single skill named `python`. The router selects among 13 specialist guides in seven categories and six shared references. Internal entry points use `GUIDE.md`; load resources relative to the owning guide. The former python-development alias is routed to the canonical scaffolding guide. FastAPI template lives with its workflow. Temporal playbook references point to the supplied testing resources; no missing originals were invented.
````

## File: SKILL.md
````markdown
 1: ---
 2: name: "python"
 3: description: >-
 4:   Master router for Python development: idiomatic language patterns, architecture, scaffolding, FastAPI, async, testing, performance, packaging, Temporal, n8n Python, and python-pptx. Use when designing, writing, debugging, error analysis, incident response, testing, or maintaining Python code.
 5: ---
 6: # Python master skill
 7: 
 8: This is the **only installable skill entry point**. All specialist documents under `guides/` are internal reference material, **not independent skills**. Route based on the user’s specific task; consult only relevant guides and any associated resources.
 9: 
10: ## Routing map
11: 
12: ### Language and architecture
13: 
14: | Task / trigger | Internal guide |
15: | --- | --- |
16: | Core language, idiomatic syntax, collections, typing | [`python`](guides/python/GUIDE.md) |
17: | Modern production Python and tooling | [`python-pro`](guides/python-pro/GUIDE.md) |
18: | Architecture and decision-making | [`python-patterns`](guides/python-patterns/GUIDE.md) |
19: 
20: ### Scaffolding and packaging
21: 
22: | Task / trigger | Internal guide |
23: | --- | --- |
24: | Project scaffolding, new repositories, python-development alias, uv, Django | [`python-development-python-scaffold`](guides/python-development-python-scaffold/GUIDE.md) |
25: | Packaging, pyproject.toml, distribution | [`python-packaging`](guides/python-packaging/GUIDE.md) |
26: 
27: ### Web services and async
28: 
29: | Task / trigger | Internal guide |
30: | --- | --- |
31: | FastAPI backends, validation, auth, persistence | [`python-fastapi-development`](guides/python-fastapi-development/GUIDE.md) |
32: | asyncio and concurrency | [`async-python-patterns`](guides/async-python-patterns/GUIDE.md) |
33: 
34: ### Testing and performance
35: 
36: | Task / trigger | Internal guide |
37: | --- | --- |
38: | pytest and unit/integration tests | [`python-testing-patterns`](guides/python-testing-patterns/GUIDE.md) |
39: | Profiling, memory, speed optimizations | [`python-performance-optimization`](guides/python-performance-optimization/GUIDE.md) |
40: 
41: ### Temporal orchestration
42: 
43: | Task / trigger | Internal guide |
44: | --- | --- |
45: | Temporal Python workflows, activities, sagas | [`temporal-python-pro`](guides/temporal-python-pro/GUIDE.md) |
46: | Temporal test environments, replay and mocking | [`temporal-python-testing`](guides/temporal-python-testing/GUIDE.md) |
47: 
48: ### n8n automation
49: 
50: | Task / trigger | Internal guide |
51: | --- | --- |
52: | Python inside n8n Code nodes | [`n8n-code-python`](guides/n8n-code-python/GUIDE.md) |
53: 
54: ### PowerPoint generation
55: 
56: | Task / trigger | Internal guide |
57: | --- | --- |
58: | PowerPoint generation via python-pptx | [`python-pptx-generator`](guides/python-pptx-generator/GUIDE.md) |
59: 
60: ## Operating procedure
61: 
62: 1. Identify the problem type and any environment constraints (Python version, framework, package manager, execution platform).
63: 2. Read the most specific internal guide first. For broad Python code quality, read `guides/python/GUIDE.md`, `guides/python-pro/GUIDE.md`, or `guides/python-patterns/GUIDE.md` as appropriate.
64: 3. For cross-cutting work, combine guides selectively: FastAPI + async + testing; packaging + scaffold; Temporal + Temporal testing; performance + testing.
65: 4. Resolve conflicts in favor of the user’s stated requirements, the actual repository and runtime, and current authoritative documentation. Older guide recommendations may need verification.
66: 5. Reuse code examples and `resources/` files from each guide when applicable. Keep relative paths relative to that guide directory.
67: 6. Validate output with the available project tests, linters, and type checkers when possible; distinguish performed verification from suggested commands.
68: 
69: ## Important scope distinctions
70: 
71: - `python-development` is a discovery alias for the canonical scaffolding guide; use that internal guide directly.
72: - [FastAPI template](guides/python-fastapi-development/resources/TEMPLATE.md) is a supporting resource for the FastAPI development guide; consult it only for FastAPI templating.
73: - `n8n-code-python` targets the n8n Code node runtime rather than unrestricted Python.
74: - `python-pptx-generator` targets generated PowerPoint decks, not all presentation workflows.
75: - `temporal-python-*` guidance applies to Temporal SDK workflows, not ordinary asyncio tasks.
76: 
77: ## Package rule
78: 
79: When maintaining this package, preserve **exactly one** file named `SKILL.md`, at `python/SKILL.md`. New specialists belong under `guides/<topic>/GUIDE.md` (with optional resources), not nested `SKILL.md` files. The archive root must contain `python/SKILL.md`.
80: 
81: 
82: ## Shared references
83: 
84: | Task | Reference |
85: | --- | --- |
86: | Idioms, typing, dataclasses, and error handling | [Language and design](references/language-and-design.md) |
87: | Scaffolding, uv, pyproject.toml, CLIs, wheels, and release checks | [Projects and packaging](references/projects-and-packaging.md) |
88: | pytest, fixtures, async tests, integration coverage, and performance | [Testing and performance](references/testing-and-performance.md) |
89: | asyncio, cancellation, and FastAPI or Django backend development | [Async and web services](references/async-and-web-services.md) |
90: | Temporal, n8n, and PowerPoint generation | [Specialized Python runtimes](references/specialized-runtimes.md) |
91: 
92: | Debugging, root cause analysis, incident response and error resolution | [Error analysis and resolution](references/error-analysis-and-resolution.md) |
93: 
94: Use current official documentation for version-sensitive behavior and reconcile it with the pinned environment. Load the relevant reference when a task enters a specialized runtime.
````

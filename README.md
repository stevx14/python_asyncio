**AsyncIO – Exercises & Real-World Concurrency Examples**

This repository contains 7 foundational exercises and 3 real-world projects designed to teach and apply Python’s asyncio library.
You will learn how to write concurrent code, when to use threads or processes, and how to combine async networking with CPU-heavy workloads.

📘 Understanding await and Asyncio
What does await do?

await tells the event loop:<br>
Pause this coroutine, give control back to the event loop, and resume execution when the awaited operation finishes.

This allows Python programs to stay non-blocking during I/O operations.

📌 Awaitable Types in Python<br>
**1. Coroutines**

    Created when calling an async def function.
    They represent pausable functions that you can await.

````
async def main():
    coro = async_func()
    result = await coro
````


Awaiting a coroutine schedules and runs it to completion.

**2. Tasks**

    Tasks wrap coroutines so they can run concurrently on the event loop.
````
task = asyncio.create_task(async_func())
result = await task
````


Tasks are scheduled immediately.<br>
They run independently until completed.<br>
They track results or exceptions.<br>
Internally, Tasks are Futures with coroutine-running logic.<br>

**3. Futures**

    Low-level primitives that represent a value that may not exist yet.
    Asyncio uses them internally—you rarely interact with them directly.

🔁 The Event Loop

The event loop is asyncio’s scheduler.
It:<br>
Starts and suspends coroutines<br>
Resumes them when ready<br>
Manages concurrent tasks<br>
Switches between tasks efficiently<br>
Run your program via:<br>
````
if __name__ == "__main__":
    asyncio.run(main())
````

🧪 Real-World Examples

Below is a summary of the three real-world examples included in the repository.

🚀 2_real_world_example_async – Async Downloads + Threaded CPU Processing

File: 2_real_world_example_async.py<br>
Demonstrates:<br>
Concurrent image downloads with asyncio.TaskGroup<br>
Offloading blocking work using asyncio.to_thread<br>
A simple edge-detection style image transformation<br>
Timing and performance tracking<br>
Technologies used:<br>
requests (blocking HTTP)<br>
PIL (Pillow)<br>
Thread-pool offloading with to_thread<br>

⚡ 3_real_world_example_async – Fully Async Downloads + ProcessPool for CPU Work

File: 3_real_world_example_async.py<br>

Upgrades from RW1:<br>
httpx.AsyncClient for real async networking<br>
aiofiles for async file writes<br>
CPU-bound operations run in a ProcessPoolExecutor<br>
Uses all available CPU cores for processing<br>
Pattern used in production:<br>
I/O-bound work → async<br>
CPU-bound work → multiprocessing<br>
Results in large speedups on multi-core machines.<br>
<br>
🔒 4_real_world_example_async – Concurrency-Limited Downloads + Multiprocessing<br>
File: 4_real_world_example_async.py<br>
Adds production-level features:<br>
Concurrency limiting with asyncio.Semaphore<br>
Prevents hitting rate limits or saturating network<br>
Configurable number of CPU workers (os.cpu_count())<br>
Async downloads + multiprocessing image processing<br>

Useful for:<br>
ETL pipelines<br>
Bulk media processing<br>
Web scraping with rate limits<br>
High-throughput async microservices<br>
import time
import asyncio

async def fetch_data(param):
	print(f"Fetching {param}")
	await asyncio.sleep(param)
	print(f"Fetched {param}")
	return f"Result: {param}"

async def main():
	task1 = fetch_data(1)
	task2 = fetch_data(2)
	result1 = await task1
	print(f"Task {task1} fully completed")
	result2 = await task2
	print(f"Task {task2} fully completed")

	return result1, result2

t1 =time.perf_counter()

results = asyncio.run(main())
print(results)

t2 = time.perf_counter()
print(f"Finished in: {t2 - t1:.2f} seconds")


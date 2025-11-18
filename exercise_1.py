import time

def fetch_data(param):
	print(f"Do something with {param}")
	time.sleep(param)
	print(f"Done with {param}")

	return f"Result: {param}"

def main():
	result1 = fetch_data(1)
	print(f"Result: {result1}")
	result2 = fetch_data(2)
	print(f"Result: {result2}")

	return result1, result2

t1 = time.perf_counter()

results = main()
print(results)

t2 = time.perf_counter()
print(f"Finished in {t2 - t1:.2f} seconds")
import time

def fetch_data(param):
    print(f"do something with {param} seconds")
    time.sleep(param)
    print(f"done with {param}")
    return f"result of {param}"

def main():
    result1 = fetch_data(1)
    print("fetch 1 fully completed")
    result2 = fetch_data(2)
    print("fetch 2 fully completed")
    return [result1, result2]


t1 = time.perf_counter()

results = main()
print(results)

t2 = time.perf_counter()
print(f"finished in {t2 - t1} seconds")
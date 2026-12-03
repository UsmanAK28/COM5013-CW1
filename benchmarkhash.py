import time

from hashtable import HashTable

LOOKUPS = 100_000

for size in [10_000, 20_000, 40_000, 80_000, 160_000, 320_000]:
    table = HashTable()
    for i in range(size):
        table.put(str(i), i)

    # look up keys spread across the table, plus misses
    start = time.perf_counter()
    for i in range(LOOKUPS):
        table.get(str(i % size))
    hit_time = time.perf_counter() - start

    start = time.perf_counter()
    for i in range(LOOKUPS):
        table.get("missing" + str(i))
    miss_time = time.perf_counter() - start

    print(f"{size:>8} entries | {LOOKUPS} hits: {hit_time:.4f}s | {LOOKUPS} misses: {miss_time:.4f}s")
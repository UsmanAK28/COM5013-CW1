from hashtable import HashTable

table = HashTable()
for i in range(10000):
    table.put(str(i), f"Contact {i}")

print(len(table))          # 10000
print(table.capacity)      # 16384
print(table.get("0"))      # Contact 0
print(table.get("9999"))   # Contact 9999
print(table.get("10000"))  # None
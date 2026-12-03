from hashtable import HashTable

table = HashTable(capacity=2)
table.put("07111", "Usman")
table.put("07222", "Alex")
table.put("07333", "Donald")   # with only 2 buckets, at least two share a bucket

print(table.get("07333"))     # Donald
print(table.get("00000"))     # None
print(len(table))             # 3
print(table.buckets)          # shows the chains
table.put("07111", "Usman Ali")  # updates, doesn't add
print(len(table))             # still 3
print(table.remove("07222"))  # True
print(len(table))             # 2
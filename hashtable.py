class HashTable:
#hash table using separate chaining to resolve collisions

    def __init__(self, capacity: int = 1000):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def _hash(self, key: str) -> int:
#to turn string key into bukcet number
        total = 0
        for char in key:
            total = (total * 31 + ord(char)) % self.capacity
        return total

    def put(self, key: str, value) -> None:
#updates vvalue if key exists, or creates key/value pair if not
        bucket = self.buckets[self._hash(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1

    def get(self, key: str):
#returns value for key, or None if not there
        bucket = self.buckets[self._hash(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return None

    def remove(self, key: str) -> bool:
#removes key, returns True if one is found
        bucket = self.buckets[self._hash(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self.size -= 1
                return True
        return False

    def __len__(self) -> int:
        return self.size
# a custom hash map that stores contacts using key-value pairs
# separate chaining allows you to have multiple entries in one bucket when collision occur
class HashMap:
    """A hash map using separate chaining to handle collisions."""

    def __init__(self, capacity=8):
        self.capacity = capacity
# creates a list of empty buckets where the key-value pairs will be stored
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

# converts a key into a bucket index
# the modulo operator keeps the index within the available capacity
    def _hash(self, key):
        return hash(key) % self.capacity

# adds a new key-value pair or updates the value if the key already exists
    def put(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

# adds a new entry to the bucket if the key was not already found
        bucket.append((key, value))
        self.size += 1

# resizes the hash map when the load factor exceeds 0.75
# this helps to reduce collisions and mantain efficient performance
        if self.size / self.capacity > 0.75:
            self._resize()

# uses the hash function to find the correct bucket and searches for the key
    def get(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for existing_key, value in bucket:
            if existing_key == key:
                return value

        return None

# finds and removes and entry from its bucket
# returns True if the entry was removed otherwise False
    def remove(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self.size -= 1
                return True

        return False

    def contains(self, key):
        return self.get(key) is not None

# goes through every bucket and returns all stored key-value pairs
# yield allows the pairs to be processed one at a time
    def items(self):
        for bucket in self.buckets:
            for key, value in bucket:
                yield key, value

    def values(self):
        for _, value in self.items():
            yield value

    def __len__(self):
        return self.size

# doubles the hash map capacity and redistributes existing entries
# each key must be hashed again because the bucket positions have changed
    def _resize(self):
        old_items = list(self.items())
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0

        for key, value in old_items:
            self.put(key, value)
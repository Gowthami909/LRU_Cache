from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            print(f"Key {key} not found.")
            return None
        self.cache.move_to_end(key)  # mark as most recently used
        print(f"Value for {key}: {self.cache[key]}")
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            evicted = self.cache.popitem(last=False)
            print(f"Evicted least recently used: {evicted}")
        print(f"Inserted/Updated: {key} -> {value}")

    def show(self):
        print("Cache state:", self.cache)


# Interactive program
if __name__ == "__main__":
    capacity = int(input("Enter cache capacity: "))
    lru = LRUCache(capacity)

    while True:
        command = input("\nEnter command (put/get/show/exit): ").strip().lower()
        
        if command == "put":
            key = input("Enter key: ")
            value = input("Enter value: ")
            lru.put(key, value)
        
        elif command == "get":
            key = input("Enter key: ")
            lru.get(key)
        
        elif command == "show":
            lru.show()
        
        elif command == "exit":
            print("Exiting program.")
            break
        
        else:
            print("Invalid command. Use put/get/show/exit.")
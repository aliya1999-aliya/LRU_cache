class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    # Add node right after head
    def add_node(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next.prev = node
        self.head.next = node

    # Remove node
    def remove_node(self, node):
        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    # Move node to front (recently used)
    def move_to_front(self, node):
        self.remove_node(node)
        self.add_node(node)

    # Remove least recently used node
    def remove_lru(self):
        lru = self.tail.prev
        self.remove_node(lru)
        return lru

    # GET operation
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self.move_to_front(node)
        return node.value

    # PUT operation
    def put(self, key: int, value: int):

        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.move_to_front(node)

        else:
            new_node = Node(key, value)
            self.cache[key] = new_node
            self.add_node(new_node)

            if len(self.cache) > self.capacity:
                lru = self.remove_lru()
                del self.cache[lru.key]
lru = LRUCache(2)

lru.put(1, 10)
lru.put(2, 20)

print(lru.get(1))  # 10

lru.put(3, 30)     # removes key 2

print(lru.get(2))  # -1
print(lru.get(3))  # 30
class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        next_node = node.next
        prev_node = node.prev
        next_node.prev = prev_node
        prev_node.next = next_node     

    def _move_to_head(self, node):
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node



    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            value = node.val
            self._remove(node)
            #move node to head as the MRU
            self._move_to_head(node)
            return value
        return -1    

        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            #move node to head MRU
            self._move_to_head(node)
        else:
            if len(self.cache) >= self.capacity:
                lru = self.tail.prev
                #remove lru
                self._remove(lru)    
                #delete
                del self.cache[lru.key]
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._move_to_head(new_node)    
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
class LRUCache:
    class ListNode:
        def __init__(self, key, prev, next):
            self.key = key
            self.prev = prev
            self.next = next
    # we need to maintain structures:
    # a canonical hashmap of keys to values
    # a linked list of LRU storage
    # a hashmap to jump into specific nodes (keyed based on key)

    def __init__(self, capacity: int):
        self.cache = {}
        self.space = capacity
        self.head = self.ListNode(None, None, None)
        self.tail = self.ListNode(None, None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.link = {}
        

    # whenever we get an element, we have to push it to the tail of the
    # linked list
    # therefore we need to maintain a head and tail pointer
    # we need a general function to extract a node from the linked list
    # where we pass in the key of the k/v pair
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        # key exists in the cache
        # retrieve the value to return
        val = self.cache[key]

        # now we need to extract it and put it at the end of the list
        # we need to check for cases in which there's only one element
            
        node = self.extract(key)
        # this unlinked them
        # there are either no nodes or some nodes left

        # there are no nodes left
        if self.head.next == self.tail:
            self.head.next = node
            self.tail.prev = node
            node.prev = self.head
            node.next = self.tail
        else:
            # there are some nodes left
            # add to tail
            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node
            
        self.link[key] = node

        return val
    # when we insert, if the size of the hashmap exceeds capacity,
    # we need to shift forward the head of our list
    # and delete the entry in the hashmap
    # we also need to check for cases of only one element
    # and then putting after only one element when head == tail
    # when we remove we need to delete the cache entry and the link entry
    def put(self, key: int, value: int) -> None:
        self.cache[key] = value
        if key in self.link:
            # it already exists in the lru
            node = self.extract(key)
            
        else:
            # it's a new element
            node = self.ListNode(key, None, None)
            self.space-=1

        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

        self.link[key] = node

        # now we need to check to see if we exceed capacity
        if self.space < 0:
            # remove the head
            # store the key
            removal = self.extract(self.head.next.key)
            
            del self.cache[removal.key]
            del self.link[removal.key]
            self.space+=1
            
    
    def extract(self, key: int) -> ListNode:
        node = self.link[key]
        
        node.prev.next = node.next
        node.next.prev = node.prev
        
        node.prev = None
        node.next = None
        return node

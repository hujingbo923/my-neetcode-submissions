class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}  # 不能用defaultdict，会自己产生0
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node) -> None:
        pre = node.prev
        nex = node.next
        pre.next = nex
        nex.prev = pre

    def insert(self, node) -> None:
        pre = self.right.prev
        nex = self.right
        pre.next = node
        node.prev = pre
        node.next = nex
        nex.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            nod = self.cache[key]
            self.remove(nod)
            self.insert(nod)
            return nod.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            nod = self.cache[key]
            self.remove(nod)
        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)
        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(self.left.next)
            del self.cache[lru.key]  # 必须先取lru，要不然找不到

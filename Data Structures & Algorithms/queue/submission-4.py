class Node:

    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class Deque:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def isEmpty(self) -> bool:
        return self.head == None

    def append(self, value: int) -> None:
        curr = Node(value)
        if self.size == 0:
            self.head = curr
            self.tail = curr
        else:
            self.tail.next = curr
            curr.prev = self.tail
            self.tail = curr 
        self.size += 1
            

    def appendleft(self, value: int) -> None:
        curr = Node(value)
        if self.size == 0:
            self.head = curr
            self.tail = curr
        else:
            curr.next = self.head
            self.head.prev = curr
            self.head = curr 
        self.size += 1

    def pop(self) -> int:
        if self.size == 0:
            return -1
        elif self.size == 1:
            value = self.tail.value
            self.head = None
            self.tail = None
            self.size -= 1
            return value
        else:
            value = self.tail.value
            self.tail = self.tail.prev
            self.size -= 1
            return value

    def popleft(self) -> int:
        if self.size == 0:
            return -1
        elif self.size == 1:
            value = self.head.value
            self.head = None
            self.tail = None
            self.size -= 1
            return value
        else:
            value = self.head.value
            self.head = self.head.next
            self.size -= 1
            return value
        

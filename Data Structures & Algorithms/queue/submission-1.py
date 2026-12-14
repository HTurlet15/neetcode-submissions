class Node:
    def __init__(self, value, previousNode, nextNode):
        self.value = value
        self.nextNode = nextNode
        self.previousNode = previousNode

class Deque:
    
    def __init__(self):
        self.head = None
        self.tail = None

    def isEmpty(self) -> bool:
        return self.tail == None

    def append(self, value: int) -> None:
        node = Node(value, None, None)
        if self.isEmpty():
            self.tail = node
            self.head = node
        else :
            node.previousNode = self.tail
            self.tail.nextNode = node
            self.tail = self.tail.nextNode


    def appendleft(self, value: int) -> None:
        node = Node(value, None, None)
        if self.isEmpty():
            self.head = node
            self.tail = node
        else :
            old = self.head
            old.previousNode = node
            self.head = node
            self.head.nextNode = old


    def pop(self) -> int:
        if self.isEmpty():
            return -1
        out = self.tail.value
        self.tail = self.tail.previousNode
        if self.tail is None:
            self.head = None
        else :
            self.tail.nextNode = None
        return out

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        out = self.head.value
        self.head = self.head.nextNode
        if self.head is None:
            self.tail = None
        else :
            self.head.previousNode = None
        return out
        

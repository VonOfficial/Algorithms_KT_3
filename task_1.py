class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
    
    def remove(self):
        if not self.head:
            return None
        removed = self.head.data
        self.head = self.head.next
        self.length -= 1
        if not self.head:
            self.tail = None
        return removed
    
    def delete(self):
        if not self.head:
            return None
        removed = self.tail.data
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current.next != self.tail:
                current = current.next
            current.next = None
            self.tail = current
        self.length -= 1
        return removed
    
    def iterate(self):
        current = self.head
        while current:
            print(current.data, end=" -> " if current.next else "\n")
            current = current.next
    
    def size(self):
        return self.length



lst = LinkedList()
lst.insert(1)
lst.insert(2)
lst.append(3)
lst.iterate()  # 2 -> 1 -> 3
print(lst.size())  # 3
print(lst.remove())  # 2
lst.iterate()  # 1 -> 3
print(lst.delete())  # 3
lst.iterate()  # 1
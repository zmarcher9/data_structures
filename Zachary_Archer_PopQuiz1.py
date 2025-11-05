class ArrayQueue:
    def __init__(self):
        self.items = []
        self.dequeue_from_rear = True
    def is_empty(self):
        return self.items == []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        if self.is_empty():
            raise IndexError('Queue is empty')
        if self.dequeue_from_rear:
            item = self.items.pop()
        else:
            item = self.items.pop(0)
        self.dequeue_from_rear = not self.dequeue_from_rear    
        return item
    def size(self):
        return len(self.items)
    def front(self):
        return self.items[0]
    
if __name__ == "__main__":
    q= ArrayQueue()
    for i in range (1,10):
        q.enqueue(i)
    result = []
    for _ in range(9):
        result.append(str(q.dequeue()))

print(">".join(result))        

    

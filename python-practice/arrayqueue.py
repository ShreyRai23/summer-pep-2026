class arrayqueue: 
    DEFAULT_CAPACITY = 10
    
    def __init__(self):
        self.data = [None] * arrayqueue.DEFAULT_CAPACITY
        self.size = 0
        self.front = 0
        
    def __len__(self):
        return self.size
    
    def is_empty(self):
        return self.size == 0
    
    def first(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.data[self.front]
    
    def dequeue(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        answer = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % len(self.data)
        self.size -= 1
        return answer
    
    def enqueue(self, e):
        if self.size == len(self.data):
            self.resize(2 * len(self.data))
        avail = (self.front + self.size) % len(self.data)
        self.data[avail] = e
        self.size += 1
        
    def resize(self, cap):
        old = self.data
        self.data = [None] * cap
        walk = self.front
        for k in range(self.size):
            self.data[k] = old[walk]
            walk = (1 + walk) % len(old)
        self.front = 0
        
queue = arrayqueue()

queue.enqueue(5)
queue.enqueue(3)

result1 = queue.dequeue()

queue.enqueue(2)
queue.enqueue(8)
result2 = queue.dequeue()

result3 = queue.dequeue()
queue.enqueue(9)
queue.enqueue(1)
result4 = queue.dequeue()

queue.enqueue(7)
queue.enqueue(6)

result5 = queue.dequeue()
result6 = queue.dequeue()

queue.enqueue(4)
result7 = queue.dequeue()
result8 = queue.dequeue()
print("Elements removed from the queue:", result1, result2, result3, result4, result5, result6, result7, result8)

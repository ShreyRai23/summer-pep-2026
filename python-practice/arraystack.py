class arraystack:
    def __init__(self):
        self.data = []
        
    def __len__(self):
        return len(self.data)
    
    def is_empty(self):
        return len(self.data) == 0
    
    def push(self, e):
        self.data.append(e)
        
    def top(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        return self.data[-1]
    
    def pop(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        return self.data.pop()


stack = arraystack()

stack.push(10)
stack.push(20)
stack.push(30)
print("Stack after adding three elements:", stack.data)

remove1 = stack.pop()
remove2 = stack.pop()

print(f"Removed: {remove1}, {remove2}")
print(f"Stack after removing two elements: {stack.data}")

remove3 = stack.pop()
remove4 = stack.pop()        
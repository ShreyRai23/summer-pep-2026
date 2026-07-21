import heaps

class PriorityQueue:
    def __init__(self):
        self.queue = []
        self.index = 0
        
    def push(self, item, priority):
        # Use a tuple of (priority, index, item) to ensure that the queue is sorted by priority,
        # and in case of ties, by the order of insertion (index).
        heaps.heappush(self.queue, (priority, self.index, item))
        self.index += 1
        
    def pop(self):
        # Pop the item with the highest priority (lowest priority number).
        return heaps.heappop(self.queue)[-1]        
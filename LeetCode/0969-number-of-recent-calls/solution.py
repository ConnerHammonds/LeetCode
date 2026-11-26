class RecentCounter:
  
    def __init__(self):
      self.queue = deque() 

    def ping(self, t: int) -> int:
      left = t - 3000
      count = 1

      for val in self.queue:
        if val >= left:
          count += 1
      
      self.queue.append(t)
      return count



# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)

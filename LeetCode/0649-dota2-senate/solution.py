class Solution:
    def predictPartyVictory(self, senate: str) -> str:
      d_queue = deque()
      r_queue = deque()
      n = len(senate)

      for i in range(len(senate)):
        if senate[i] == 'D':
          d_queue.append(i)
        if senate[i] == 'R':
          r_queue.append(i)
      
      while len(r_queue) > 0 and len(d_queue) > 0:
        if r_queue[0] < d_queue[0]:
          d_queue.popleft()
          r_queue.append(r_queue[0]+n)
          r_queue.popleft()
        else:
          r_queue.popleft()
          d_queue.append(d_queue[0]+n)
          d_queue.popleft()
      
      if r_queue:
        return 'Radiant'
      else:
        return 'Dire'
        


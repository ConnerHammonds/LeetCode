class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
      heapq.heapify_max(stones)
      
      while len(stones) > 1:
        y = heapq.heappop_max(stones)

        if stones[0] == y:
          heapq.heappop_max(stones)
        else:
          x = heapq.heappop_max(stones)
          heapq.heappush_max(stones, y-x)

      if stones:
        return stones[0]
      else:
        return 0

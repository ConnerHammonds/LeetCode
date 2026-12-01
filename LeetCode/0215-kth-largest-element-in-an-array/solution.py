class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
      heap = []

      for num in nums:
        if not heap or num > heap[0] or len(heap) < k:
          heapq.heappush(heap, num)
        while len(heap) > k:
          heapq.heappop(heap)

      return heap[0]

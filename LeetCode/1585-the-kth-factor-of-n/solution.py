class Solution:
    def kthFactor(self, n: int, k: int) -> int:
      arr = []

      for factor in range(1, n+1):
        if n % factor == 0:
          arr.append(factor)

      if k <= len(arr):
        return arr[k-1]
      else:
        return -1

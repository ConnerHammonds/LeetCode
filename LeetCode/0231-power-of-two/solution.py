class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
      def power(x):
        if 2**x > n:
          return False
        elif 2**x == n:
          return True
        else:
          return power(x+1)
      return power(0)

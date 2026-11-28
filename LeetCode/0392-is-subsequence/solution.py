class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
      p1 = 0
      p2 = 0

      if len(s) == 0:
        return True

      for p2 in range(len(t)):
        if s[p1] == t[p2]:
          p1 += 1
        if p1 == len(s):
          return True
      
      return False

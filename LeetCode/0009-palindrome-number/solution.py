class Solution:
    def isPalindrome(self, x: int) -> bool:
      rev = 0
      orig = x
      if x < 0:
        return False
      
      while x > 0:
        digit = x % 10
        x -= digit
        x //= 10

        rev *= 10
        rev += digit
        
      return orig == rev

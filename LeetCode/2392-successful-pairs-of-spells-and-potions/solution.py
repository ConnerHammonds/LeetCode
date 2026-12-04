class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
      potions.sort()
      
      l = 0
      r = len(potions)-1
      res = []

      for spell in spells:

        while l <= r:
          m = l + (r-l) // 2
          
          if spell * potions[m] >= success:
            r = m-1
          else:
            l = m+1

        num_of_success = len(potions) - l 
        res.append(num_of_success)
        l = 0
        r = len(potions)-1  

      return res

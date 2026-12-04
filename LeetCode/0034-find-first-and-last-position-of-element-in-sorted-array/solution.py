class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
      if not nums:
        return [-1, -1]

      l = 0
      r = len(nums) - 1

      while l <= r:
        m = l + (r-l) // 2

        if nums[m] >= target:
          r = m-1
        else:
          l = m+1
      

      if l == len(nums) or nums[l] != target:
        return [-1, -1]
      start = l
      r = len(nums) - 1


      while l <= r:
        m = l + (r-l) // 2

        if nums[m] <= target:
          l = m+1
        else:
          r = m-1
      
      return [start, r]

class Solution:
    def sortColors(self, nums: list[int]) -> None:
      for i in range(len(nums)):
        while i != 0 and nums[i] < nums[i-1]:
          nums[i], nums[i-1] = nums[i-1], nums[i]
          i -= 1

class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
      #append columns to a list of nested lists (arr)
      #iterate through the rows and check if it's in the arr
      #if it, increment count by 1

      count = 0
      arr = [[] for _ in range(len(grid))]

      for col in range(len(grid)):
        for row in range(len(grid[0])):
          arr[row].append(grid[col][row])
      
      for row in grid:
        for col in arr:
          if row == col:
            count += 1

      return count
        

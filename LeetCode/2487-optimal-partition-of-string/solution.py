class Solution:
    def partitionString(self, s: str) -> int:
      cur_partition = set()
      count = 1
      i = 0

      while i < len(s):
        if s[i] not in cur_partition:
          cur_partition.add(s[i])
          i += 1
        else:
          cur_partition.clear()
          count += 1
      return count


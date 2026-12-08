# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
      if not head or head.next == None:
        return None

      slow = head
      fast = head #initialize both pointers to the beginning of the list

      while fast != None:
        fast = fast.next
        if fast == None:
          break
        fast = fast.next
        prev = slow
        slow = slow.next

      prev.next = slow.next
      return head

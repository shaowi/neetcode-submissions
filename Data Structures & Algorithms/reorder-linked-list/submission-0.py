# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack = []
        curr = head
        n = 0

        while curr:
            stack.append(curr)
            curr = curr.next
            n += 1
        
        curr = head
        for _ in range(n // 2):
            _next = stack.pop()
            temp = curr.next
            curr.next = _next
            _next.next = temp
            curr = temp
        
        curr.next = None

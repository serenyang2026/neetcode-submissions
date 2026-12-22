# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        

        def reverse(start, end):
            prev, cur = end, start
            while cur != end:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp
            return prev
        
        dummy = ListNode(0, head)
        groupPrev = dummy

        while True:
            kth = groupPrev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            end = kth.next

            start = groupPrev.next
            groupPrev.next = reverse(start, end)

            groupPrev = start



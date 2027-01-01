# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        s = ListNode()
        l = ListNode()
        d1, d2 = s, l
        cur = head
        while cur:
            if cur.val < x:
                d1.next = cur
                d1 = d1.next
            else:
                d2.next = cur
                d2 = d2.next
            cur = cur.next
        d2.next = None
        d1.next = l.next
        return s.next

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
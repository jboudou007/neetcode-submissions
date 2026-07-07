# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(val=-1, next=head)
        groupPrev = dummy

        while True:
            kth = groupPrev
            # Step 1: move kth forward k times
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next  # not enough nodes left

            groupNext = kth.next  # node after the group

            # Step 2: reverse group
            prev, curr = kth.next, groupPrev.next
            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

            # Step 3: reconnect
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp

        
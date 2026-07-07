# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        q = deque()
        dummy = ListNode(0)
        dummy.next = head
        current = dummy.next

        while current:
            q.append(current)
            current = current.next

        current = dummy
        even = False

        while q:
            node = q.pop() if even else q.popleft()
            node.next = None
            current.next = node
            current = current.next
            even ^= True

        
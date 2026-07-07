# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head or not head.next:
            return

        #find the middle
        slow , fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        #reverse the seconde half
        current = slow.next
        prev = None

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        slow.next = None    

        # Step 3: Merge the two halves
        head1, head2 = head, prev
        while head2:
            temp1 = head1.next
            temp2 = head2.next

            head1.next = head2
            head2.next = temp1

            head1 = temp1
            head2 = temp2




        
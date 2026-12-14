# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Modify links in-place. Do not return a new head or change values.
        # TODO: Handle lists too short to need reordering.
        if head is None or head.next is None:
            return

        # TODO: Find the middle and disconnect the two halves.
        fastPtr = head
        slowPtr = head

        while fastPtr.next is not None and fastPtr.next.next is not None:
            fastPtr = fastPtr.next.next
            slowPtr = slowPtr.next

        head2 = slowPtr.next
        slowPtr.next = None

        # TODO: Reverse the second half (Save -> Flip -> Shift).

        current = head2
        prev = None
        while current is not None:
            next2 = current.next

            current.next = prev
            prev = current

            current = next2

        head2 = prev

        # TODO: Weave the two halves, saving links before overwriting them.
        p1 = head
        q2 = head2
        while q2 is not None:
            p1N = p1.next
            q2N = q2.next

            p1.next = q2 
            q2.next = p1N

            p1 = p1N
            q2 = q2N

        return
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head
        slow = head

        # TODO: Traverse safely and detect whether a node is revisited.
        while fast is not None and fast.next is not None:
            fast = fast.next.next
            slow = slow.next
            # TODO: Return whether a cycle exists. Do not modify the list.
            if (fast == slow):
                return True

        return False

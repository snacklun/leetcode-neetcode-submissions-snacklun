# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        currentPtr = head
        
        prevPtr = None

        while currentPtr is not None:
            nextPtr = currentPtr.next

            currentPtr.next = prevPtr
            prevPtr = currentPtr

            currentPtr = nextPtr

        return prevPtr

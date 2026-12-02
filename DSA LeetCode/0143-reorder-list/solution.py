# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if head is None:
            return head
        
        fast = head
        slow = head
        while fast.next is not None and fast.next.next is not None:
            fast = fast.next.next
            if slow.next is not None:
                slow = slow.next
        
        head2 = slow.next
        slow.next = None
        
        prevNode = None
        currNode = head2
        while currNode is not None:
            nextNode = currNode.next
            currNode.next = prevNode

            prevNode = currNode
            currNode = nextNode
        
        head2 = prevNode
        
        p1 = head
        q2 = head2

        while q2 is not None:
            p1N = p1.next
            q2N = q2.next

            p1.next = q2
            q2.next = p1N

            p1 = p1N
            q2 = q2N
            
        return head

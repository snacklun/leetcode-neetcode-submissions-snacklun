# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        # TODO: Handle an empty collection of lists.
        if len(lists) == 0:
            return None
        
        while len(lists) > 1:
            next_round = []
            for i in range(0,len(lists), 2):
                if i + 1 < len(lists):
                    listMerge = self.mergeTwoLists(lists[i], lists[i+1])
                    next_round.append(listMerge)
                else:
                    next_round.append(lists[i])
            lists = next_round

        # TODO: Plan how to combine lists using the two-list helper.
        # TODO: Return the final merged head.
        return lists[0]   
           
           
    def mergeTwoLists(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:
        # Restored from your saved merge-two-sorted-linked-lists/submission-6.py.
        if list1 is None:
            return list2
        if list2 is None:
            return list1

        dummy = ListNode(0, None)
        tail = dummy
        l1 = list1
        l2 = list2
        while l1 is not None and l2 is not None:
            if l1.val > l2.val:
                tail.next = l2
                l2 = l2.next
            else:
                tail.next = l1
                l1 = l1.next
            tail = tail.next

        if l1 is None:
            tail.next = l2
        else:
            tail.next = l1

        return dummy.next


    



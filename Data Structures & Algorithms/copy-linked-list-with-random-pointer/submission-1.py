"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # One-pass practice: create copies on demand, then reuse them.
        # TODO: Handle an empty list.
        if head is None:
            return None

        copies = {}
        current = head

        while current is not None:
            # TODO: If current is missing from copies, create and store its copy.
            if current not in copies:
                copies[current] = Node(current.val) 
            # Store it BEFORE processing references (self-random is possible).

            # TODO: For each non-None target (current.next, current.random),
            newCurrent = copies[current]
            if current.next is None:
                newCurrent.next = None
            if current.random is None:
                newCurrent.random = None

            if current.next not in copies and current.next is not None:
                copies[current.next] = Node(current.next.val)

            if current.random not in copies and current.random is not None:
                copies[current.random] = Node(current.random.val)

            # create and store a copy ONLY if that target is missing.
            # TODO: Connect the current copy's next and random to mapped copies.
            if current.next is not None:
                newCurrent.next = copies[current.next]

            if current.random is not None:
                newCurrent.random = copies[current.random]

            # A None target must remain None.
            current = current.next

        return copies[head]

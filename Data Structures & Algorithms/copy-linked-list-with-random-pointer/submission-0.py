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
        if head is None:
            return None
        # TODO: Pass 1: Create each copy and map original node -> copied node.
        firstHead = head
        dummy = Node(0)
        secondHead = dummy
        hashmap = {}
        while firstHead is not None:
            newNode = Node(firstHead.val)
            
            hashmap[firstHead] = newNode
            secondHead.next = newNode

            firstHead = firstHead.next
            secondHead = secondHead.next

        # TODO: Pass 2: Connect each copy's next and random using the map.
        firstHead = head
        secondHead = dummy.next
        while firstHead is not None:
            if firstHead.random is None:
                secondHead.random = None
            else:
                nodeToFind = firstHead.random
                nodeFindClone = hashmap[nodeToFind]
                secondHead.random = nodeFindClone

            firstHead = firstHead.next
            secondHead = secondHead.next

        return dummy.next
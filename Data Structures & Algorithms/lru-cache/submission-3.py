class Node:
    def __init__(self, key: int = 0, value: int = 0):
        # TODO: Store key and value on this node.
        self.key = key
        self.value = value
        # TODO: Initialize prev and next to None.
        self.NodePrev = None
        self.NodeNext = None
        pass


class LRUCache:
    def __init__(self, capacity: int):
        # TODO: Initialize storage and track usage order.
        
        self.map = {}
        self.head = Node(0,0)
        self.tail = Node(0,0)
        self.head.NodeNext = self.tail 
        self.tail.NodePrev = self.head
        self.capacity = capacity
        pass

    def _remove(self, node: Node) -> None:
        # TODO: Connect node's previous neighbor to its next neighbor.
        nodeP = node.NodePrev
        nodeN = node.NodeNext
        
        nodeP.NodeNext = nodeN
        # TODO: Connect node's next neighbor back to its previous neighbor.
        
        nodeN.NodePrev = nodeP
        pass

    def _insert_mru(self, node: Node) -> None:
        # TODO: Save the node currently just before self.tail.
        nodeP = self.tail.NodePrev

        nodeP.NodeNext = node 
        node.NodeNext = self.tail
        node.NodePrev = nodeP

        self.tail.NodePrev = node
        # TODO: Link node between that neighbor and self.tail (four pointers).
        pass

    def get(self, key: int) -> int:

        if key not in self.map:
            return -1
        # TODO: Return -1 if absent; otherwise mark as recently used.
        self._remove(self.map[key])
        self._insert_mru(self.map[key])

        return self.map[key].value

    def put(self, key: int, value: int) -> None:
        
        # TODO 1: Check whether key already exists in self.map.
        if key in self.map:
            node = self.map[key]
            node.value = value
            self._remove(node)
            self._insert_mru(node)
            return
        # TODO 4 (new): Create a Node with the supplied key and value.
        newNode = Node(key,value)
        # TODO 5 (new): Store key -> node in self.map and insert at MRU.
        self.map[key] = newNode
        # TODO: Insert newNode at MRU using your helper.
        self._insert_mru(newNode)
        # TODO 6: If map size exceeds capacity, identify the LRU node.

        if self.capacity < len(self.map):
            # TODO: Get the LRU node from self.head.NodeNext.
            unlinkNode = self.head.NodeNext
            # TODO: Unlink it, then delete its key from self.map.
            self._remove(unlinkNode)
            self.map.pop(unlinkNode.key)
            pass
        # TODO 7: Unlink that LRU node and delete its key from self.map.
        return None
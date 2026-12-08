# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # TODO: Handle an empty tree.
        if root is None:
            return 0;
        # TODO: Initialize a deque of (node, depth) pairs and max_depth.
        tree_deque = deque([(root,1)])
        max_depth = 1
        # TODO: While the queue is not empty:
        while len(tree_deque) != 0:
        #       Remove the front (node, depth) pair.

            top_tree = tree_deque.popleft()
            if max_depth < top_tree[1]:
                max_depth = top_tree[1]
        #       Update max_depth if this depth is larger.
            current_depth = top_tree[1] + 1
            if top_tree[0].left is not None:
                tree_deque.append((top_tree[0].left,current_depth))
            if top_tree[0].right is not None:
                tree_deque.append((top_tree[0].right, current_depth))
        #       Add each existing child with depth + 1.
        # TODO: Return max_depth.

        return max_depth

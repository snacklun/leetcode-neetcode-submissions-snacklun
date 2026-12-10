# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0
        def height(node: TreeNode | None) -> int:
            if node is None:
                return 0
            # TODO: Compute both child heights using DFS.
            left_height = height(node.left)
            right_height = height(node.right)

            # TODO: Update the best diameter (edges).
            self.best = max(left_height + right_height, self.best)
            return 1 + max(left_height, right_height)
            # TODO: Return this subtree's height (nodes).
        height(root)
        return self.best
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def height(node: TreeNode | None) -> int:
            # TODO: Handle an empty subtree.
            if node is None:
                return 0

            # TODO: Find both child heights.
            left_height = height(node.left)
            if left_height == -1:
                return -1
            right_height = height(node.right)

            # TODO: Propagate failure or detect imbalance.
            if right_height == -1 or abs(left_height - right_height) > 1:
                return -1
            else:
                 # TODO: Return the valid subtree height.     
                return 1 + max(left_height, right_height)
            # TODO: Convert the helper result into a boolean.
        return height(root) != -1

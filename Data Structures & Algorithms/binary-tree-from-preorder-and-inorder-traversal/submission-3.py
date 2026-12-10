# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # create a hash map of key value from the value, inices
        # Create a dfs operation that basically has two numbers, left and right
        # if left >= right, then skip
        # create new node, and perform dfs on the left and right, separating the limits to the index of middle
        indexes = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0
        def dfs(l,r):
            if l > r:
                return None
            val = preorder[self.pre_idx]
            self.pre_idx += 1
            mid = indexes[val]

            root = TreeNode(val)
            root.left = dfs(l, mid -1)
            root.right = dfs(mid+1, r)
            return root
        return dfs(0, len(inorder) - 1)

            
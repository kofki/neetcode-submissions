# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # the idea is that in preorder, first number is always root
        # any numbers that are left to the current number in inorder are left subtree
        # any numbers that are right to the current in number in inorder are right subtree
        # to make lookup what is the position of current number from preorder in inorder,
        # we can use a hash map to precompute the indexes of each value so it is O(1) lookup
        # use an index of preorder since that is how we navigate
        indexes = {k: v for v, k in enumerate(inorder)}
        self.pre_idx = 0
        def dfs(l, r):
            if r < l: # skip if we have values beyond the limit
                return None
            val = preorder[self.pre_idx]
            self.pre_idx += 1
            
            root = TreeNode(val)
            mid = indexes[val]
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)
            return root
        return dfs(0, len(preorder) -1)

        
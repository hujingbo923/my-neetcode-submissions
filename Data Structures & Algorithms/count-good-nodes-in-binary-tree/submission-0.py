# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        cnt = 0

        def dfs(node, maxium):
            nonlocal cnt
            if node == None:
                return
            if node != None and node.val >= maxium:
                cnt += 1
                maxium = node.val
            dfs(node.left, maxium)
            dfs(node.right, maxium)

        dfs(root, -1000)
        return cnt

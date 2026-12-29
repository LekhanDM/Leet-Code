# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        paths: list[str] = []

        def dfs(node: TreeNode | None, current: list[str]) -> None:
            if not node:
                return

            current.append(str(node.val))

            if node.left is None and node.right is None:
                paths.append("->".join(current))
            else:
                dfs(node.left, current)
                dfs(node.right, current)

            current.pop()  # backtrack

        dfs(root, [])
        return paths
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"{self.val}"

class Solution:
    def __init__(self):
        self.contador = 0

    def kth_smallest(self, root: TreeNode | None, k: int) -> int | None:
        if root is None:
            return None

        left = self.kth_smallest(root.left, k)

        if left is not None:
            return left

        self.contador += 1

        if self.contador == k:
            return root.val

        return self.kth_smallest(root.right, k)

        

root = TreeNode(4)
root.left = TreeNode(2)
root.left.left = TreeNode(1)
root.right = TreeNode(5)
root.right.right = TreeNode(6)

pr = Solution()

print(pr.kth_smallest(root, 3))

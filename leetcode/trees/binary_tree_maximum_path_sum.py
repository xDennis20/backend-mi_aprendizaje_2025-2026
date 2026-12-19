class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum(root: TreeNode | None) -> int:
    suma_max = float("-inf")

    def dfs(node: TreeNode | None) -> int:
        if not node:
            return 0

        nonlocal suma_max

        left = dfs(node.left)
        right = dfs(node.right)

        suma = left + node.val + right

        if suma > suma_max:
            suma_max = suma

        return max(0, node.val + max(left, right))

    dfs(root)

    return suma_max
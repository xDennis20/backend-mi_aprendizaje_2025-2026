class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def is_valid_bst(root: TreeNode | None) -> bool:
    def dfs(node: TreeNode | None, minimo: float | int = float("-inf"), maximo: float | int = float("inf")) -> bool:
        if not node:
            return True

        if not (minimo < node.val < maximo):
            return False

        return dfs(node.left, minimo, node.val) and dfs(node.right, node.val, maximo)

    return dfs(root)
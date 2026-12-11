class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"{self.val}"

def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    dict_posicion = {valor: i for i, valor in enumerate(inorder)}
    contador = 0
    def dfs(izq: int, der: int) -> TreeNode | None:
        if izq > der:
            return None
        nonlocal contador
        value, node = (preorder[contador], TreeNode(preorder[contador]))

        mid = dict_posicion.get(value)
        contador+=1

        node.left = dfs(izq, mid - 1)
        node.right = dfs(mid + 1, der)

        return node

    return dfs(0, len(preorder) - 1)

print(build_tree([3,9,20,15,7], [9,3,15,20,7]))
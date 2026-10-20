# Binary Search Tree implementation with insertion and traversals

class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Insert key into BST while ignoring duplicates
    def insert(self, key):
        self.root = self._insert_rec(self.root, key)

    def _insert_rec(self, node, key):
        if node is None:
            return TreeNode(key)
        if key < node.key:
            node.left = self._insert_rec(node.left, key)
        elif key > node.key:
            node.right = self._insert_rec(node.right, key)
        return node

    # Return keys in sorted order via inorder traversal
    def inorder(self):
        result = []
        self._inorder_rec(self.root, result)
        return result

    def _inorder_rec(self, node, result):
        if node:
            self._inorder_rec(node.left, result)
            result.append(node.key)
            self._inorder_rec(node.right, result)


def main():
    bst = BinarySearchTree()
    for val in [50, 30, 70, 20, 40]:
        bst.insert(val)
    print("Inorder:", bst.inorder())


if __name__ == "__main__":
    main()
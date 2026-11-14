# Binary Search Tree interactive CLI using dictionary dispatch

class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Insert key into BST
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

    # Search for a target key iteratively
    def search(self, key):
        curr = self.root
        while curr:
            if key == curr.key:
                return True
            curr = curr.left if key < curr.key else curr.right
        return False

    # Return minimum key in BST
    def find_min(self):
        if not self.root:
            return None
        curr = self.root
        while curr.left:
            curr = curr.left
        return curr.key

    # Inorder traversal
    def inorder(self):
        result = []
        self._inorder_rec(self.root, result)
        return result

    def _inorder_rec(self, node, result):
        if node:
            self._inorder_rec(node.left, result)
            result.append(node.key)
            self._inorder_rec(node.right, result)

    # Preorder traversal
    def preorder(self):
        result = []
        self._preorder_rec(self.root, result)
        return result

    def _preorder_rec(self, node, result):
        if node:
            result.append(node.key)
            self._preorder_rec(node.left, result)
            self._preorder_rec(node.right, result)


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Enter an integer.")


def cmd_insert(bst):
    val = read_int("Enter key to insert: ")
    bst.insert(val)
    print(f"Inserted {val}.")


def cmd_search(bst):
    val = read_int("Enter key to search: ")
    print("Found." if bst.search(val) else "Not found.")


def cmd_min(bst):
    minimum = bst.find_min()
    print("Minimum key:", minimum if minimum is not None else "Tree is empty.")


def cmd_inorder(bst):
    print("Inorder:", bst.inorder())


def cmd_preorder(bst):
    print("Preorder:", bst.preorder())


def main():
    bst = BinarySearchTree()
    # Map CLI commands to handler functions
    dispatcher = {
        "insert": cmd_insert,
        "search": cmd_search,
        "min": cmd_min,
        "inorder": cmd_inorder,
        "preorder": cmd_preorder,
    }

    while True:
        op = input("\nOperation (insert/search/min/inorder/preorder/exit): ").strip().lower()
        if op == "exit":
            print("Exiting program.")
            break
        if op in dispatcher:
            dispatcher[op](bst)
        else:
            print("Invalid operation.")


if __name__ == "__main__":
    main()
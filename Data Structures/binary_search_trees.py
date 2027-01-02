class Node:

    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, val):
        current = self.root
        if current is None:
            self.root = Node(val)
            return

        while current is not None:
            if val < current.val:
                if current.left is None:
                    current.left = Node(val)
                    return
                current = current.left
            elif val > current.val:
                if current.right is None:
                    current.right = Node(val)
                    return
                current = current.right
            else:
                return

    def search(self, val):
        current = self.root

        if current is None:
            print("The tree is empty")

        while current is not None and val != current.val:
            if val > current.val:
                current = current.right

            elif val < current.val:
                current = current.left

        return current

    def delete(self, val):

        current = self.root
        parent = None

        while current is not None and val != current.val:
            parent = current

            if val > current.val:
                current = current.right

            elif val < current.val:
                current = current.left

        if current is None:
            return

        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right

            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            current.val = successor.val

            current = successor
            parent = successor_parent

        if current.left is not None:
            child = current.left
        else:
            child = current.right

        if parent is None:
            self.root = child
        elif parent.left is current:
            parent.left = child
        else:
            parent.right = child

    def inorder(self):
        values = []

        def visit(node):
            if node is None:
                return
            visit(node.left)
            values.append(node.val)
            visit(node.right)

        visit(self.root)
        return values


myTree = BinarySearchTree()

myTree.insert(5)
myTree.insert(10)
myTree.insert(23)
myTree.insert(2)
myTree.insert(1)
myTree.insert(4)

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
        if current == None:
            self.root = Node(val)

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


myTree = BinarySearchTree()

myTree.insert(5)
myTree.insert(10)
myTree.insert(23)
myTree.insert(2)
myTree.insert(1)
myTree.insert(4)

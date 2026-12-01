class Node:
    def __init__(self, value):
        self.right = None
        self.left = None
        self.data = value

    def insert(root, value):
        if root is None:
            return Node(value)

        if root.data == value:
            return root

        if root.data > value:
            root.left = Node.insert(root.left, value)
        else:
            root.right = Node.insert(root.right, value)

        return root

    def Inorder(root):
        if root is not None:
            Node.Inorder(root.left)
            print(root.data, end=" ")
            Node.Inorder(root.right)

    def search(root, value):
        if root is None:
            print("Element is not found")
            return

        if root.data == value:
            print("Element is found")
            return

        if root.data > value:
            Node.search(root.left, value)
        else:
            Node.search(root.right, value)


root = Node.insert(None, 20)
root = Node.insert(root, 15)
root = Node.insert(root, 30)
root = Node.insert(root, 40)
root = Node.insert(root, 12)
root = Node.insert(root, 18)
root = Node.insert(root, 32)
root = Node.insert(root, 50)

print("Inorder Traversal:")
Node.Inorder(root)

print("\nSearching:")
Node.search(root, 32)

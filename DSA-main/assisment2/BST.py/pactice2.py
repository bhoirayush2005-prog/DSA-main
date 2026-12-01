class Node:
    def __init__(self,value):
        self.left = None
        self.right = None
        self.data = value
    def insert(root,value):
        if (root == None):
            return Node(value)
        if (root.data == value):
            return root
        if root.data > value:
            root.left = Node.insert(root.left,value)
        else:
            root.right = Node.insert(root.right,value)

        return root
    
    def inorder(root):
        if (root is not None):
            Node.inorder(root.left)
            print(root.data,end =" ")
            Node.inorder(root.right)

    def preorder(root):
        if (root is not None):
            print(root.data,end =" ")
            Node.preorder(root.left)
            Node.preorder(root.right)

    def postorder(root):
        if (root is not None):
            Node.postorder(root.left)
            Node.postorder(root.right)
            print(root.data,end =" ")

    def search(root,value):
        if root == None:
            print("element not found")
            return 
        if root.data == value:
            print("element was found")
            return
        if root.data > value:
            root.left = Node.search(root.left,value)
        else:
            root.right = Node.search(root.right,value)

        return root

root = Node.insert (None,20)
root = Node.insert (root,15)
root = Node.insert (root,30)
root = Node.insert (root,40)
root = Node.insert (root,12)
root = Node.insert (root,18)
root = Node.insert (root,32)
root = Node.insert (root,50)


print("printing inorder:")
Node.inorder(root)
print("\nprinting preorder:")
Node.preorder(root)
print("\nprinting postorder:")
Node.postorder(root)
print("\nsearching....")
Node.search(root,99)
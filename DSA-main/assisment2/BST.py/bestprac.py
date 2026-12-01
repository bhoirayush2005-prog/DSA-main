class Node:
    def __init__(self,value):
        self.data = value
        self.left = None
        self.right = None

    def insert(root,value):
        if (root == None):
            return Node(value)
        if (root.data == value):
            return root
        if (root.data > value):
            root.left = Node.insert(root.left,value)
        else:
            root.right = Node.insert(root.right,value)

        return root
    
    def preorder(root):
        if (root != None):
            print(root.data, end=" ")
            Node.preorder(root.left)
            Node.preorder(root.right)
    def Inorder(root):
        if (root != None):
            Node.Inorder(root.left)
            print(root.data, end=" ")
            Node.Inorder(root.right)
    def postorder(root):
        if (root != None):
            Node.preorder(root.left)
            Node.preorder(root.right)
            print(root.data, end=" ")
    def search(root,value):
        if (root == None):
            print("element not found")
            return 
        if (root.data == value):
            print("element was found")
            return
        if (root.data > value):
            root.left = Node.search(root.left,value)
        else:
            root.right = Node.search(root.right,value)
    def delete(root,value):
        if (root == None):
            return root
        if (root.data > value):
            root.left = None.delete(root.left,value)
        if (root.data < value):
            root.right = None.delete(root.right ,value)
        else:
            if (root.left == None):
                return root.right
            if(root.right == None):
                return root.left
            else:
                return root
root = Node.insert(None,50)
root = Node.insert(root,96)
root = Node.insert(root,22)
root = Node.insert(root,10)
root = Node.insert(root,56)
root = Node.insert(root,72)
root = Node.insert(root,99)
root = Node.insert(root,33)
root = Node.insert(root,66)
root = Node.insert(root,91)
root = Node.insert(root,78)
root = Node.insert(root,44)

Node.Inorder(root)
print("\n")
Node.preorder(root)
print("\n")
Node.postorder(root)
print("\n")
Node.search(root,99)

root = Node.delete(root,10)

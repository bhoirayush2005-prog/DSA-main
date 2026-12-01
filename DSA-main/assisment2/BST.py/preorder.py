class Node:
    def __init__(self,value):
        self.left = None
        self.right = None
        self.value = value
    def insert(root,value):
        if(root == None):
            return Node(value)
        if(root.value == value):
            return root
        if(root.value > value):
            root.left = Node.insert(root.left,value)
        else:
            root.right = Node.insert(root.right,value) 
        return root
def Preorder(root):
    if (root != None):
        print(root.value,end = " ")
        Preorder(root.left)
        Preorder(root.right)
def Inorder(root):
    if (root != None):
        Inorder(root.left)
        print(root.value,end = " ")
        Inorder(root.right)
def Postorder(root):
    if (root != None):
        Postorder(root.left)
        Postorder(root.right)
        print(root.value,end = " ")




root = Node(1)
root.left = Node(3)
root.right = Node(5)
root.left.left = Node(2)
root.left.right = Node(4)
root.right.right = Node(8)


print(Preorder(root))

print(Inorder(root))

print(Postorder(root))

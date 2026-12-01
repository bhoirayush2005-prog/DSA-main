class Node:
    def __init__ (self,value):
        self.right=None
        self.left = None
        self.data = value

    def insert(root,value):
        if (root == None):
            return Node(value)
        if (root.data == value):
            return root
        if root.data > value:
            root.left = Node.insert(root.left,value)
        else:
            root.right =Node.insert(root.right,value)
        return root
    def Inorder(root):
        if (root != None):
            Node.Inorder(root.left)
            print(root.value,end = " ")
            Node.Inorder(root.right)
    def search(root,value):
            if (root == None):
                print("element is not found",end="\n")
                return 
            if (root.data == value):
                print("element is found",end="\n")
                return 
            if root.data > value:
                Node.search(root.left,value)
            else:
                Node.search(root.right,value)


root = Node.insert (None,20)
root = Node.insert (root,15)
root = Node.insert (root,30)
root = Node.insert (root,40)
root = Node.insert (root,12)
root = Node.insert (root,18)
root = Node.insert (root,32)
root = Node.insert (root,50)

Node.Inorder()

class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

class Singlylinkedlist:
    def __init__(self,head=None):
        self.head = head
    def InsertAttheend(self,value):
        temp = Node(value)
        if(self.head != None):
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp
    def InsertAtTheBeg(self,value):
        temp = Node(value)
        temp.next = self.head
        self.head = temp

    def printll(self):
        t1 = self.head
        while(t1 is not None):
            print(t1.data)
            t1 = t1.next


obj = Singlylinkedlist()
obj.InsertAttheend(10)
obj.InsertAttheend(11)
obj.InsertAttheend(12)
obj.InsertAttheend(13)
obj.InsertAttheend(14)
obj.InsertAtTheBeg(5)

obj.printll()

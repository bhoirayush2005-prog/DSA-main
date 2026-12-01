
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Singlylinkedlist:
    def __init__(self, head=None):
        self.head = head

    # 1. Insert Product
    def InsertAttheend(self, value):
        temp = Node(value)

        if self.head != None:
            t1 = self.head

            while t1.next != None:
                t1 = t1.next

            t1.next = temp

        else:
            self.head = temp

        print("Product Added Successfully")

    # 2. Search Product
    def SearchProduct(self, pid):
        t1 = self.head

        while t1 != None:
            if t1.data[0] == pid:
                print("Product Found")
                print("ID:", t1.data[0])
                print("Name:", t1.data[1])
                print("Quantity:", t1.data[2])
                print("Price:", t1.data[3])
                return

            t1 = t1.next

        print("Product Not Found")

    # 3. Update Quantity
    def UpdateQuantity(self, pid, qty):
        t1 = self.head

        while t1 != None:
            if t1.data[0] == pid:
                t1.data[2] = qty
                print("Quantity Updated")
                return

            t1 = t1.next

        print("Product Not Found")

    # 4. Delete Product
    def DeleteProduct(self, pid):
        t1 = self.head
        prev = None

        while t1 != None:
            if t1.data[0] == pid:

                if prev == None:
                    self.head = t1.next

                else:
                    prev.next = t1.next

                print("Product Deleted")
                return

            prev = t1
            t1 = t1.next

        print("Product Not Found")

    # 5. Display All Products
    def printll(self):
        t1 = self.head

        if t1 == None:
            print("List is Empty")
            return

        while t1 != None:
            print("Product ID:", t1.data[0])
            print("Product Name:", t1.data[1])
            print("Quantity:", t1.data[2])
            print("Price:", t1.data[3])
            print("-------------------")

            t1 = t1.next

    # 6. Highest Price Product
    def HighestPrice(self):
        if self.head == None:
            print("List is Empty")
            return

        t1 = self.head
        highest = t1

        while t1 != None:
            if t1.data[3] > highest.data[3]:
                highest = t1

            t1 = t1.next

        print("Highest Price Product:")
        print(highest.data)

    # 7. Low Stock Products
    def LowStock(self, limit):
        t1 = self.head
        found = False

        while t1 != None:
            if t1.data[2] < limit:
                print(t1.data)
                found = True

            t1 = t1.next

        if found == False:
            print("No Low Stock Products")


# Main Program
obj = Singlylinkedlist()

while True:

    print("\n----- SUPERMARKET MANAGEMENT -----")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Update Quantity")
    print("4. Delete Product")
    print("5. Display All Products")
    print("6. Highest Price Product")
    print("7. Display Low Stock Products")
    print("8. Exit")

    ch = int(input("Enter Your Choice: "))

    if ch == 1:
        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        qty = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        value = [pid, name, qty, price]

        obj.InsertAttheend(value)

    elif ch == 2:
        pid = int(input("Enter Product ID: "))
        obj.SearchProduct(pid)

    elif ch == 3:
        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter New Quantity: "))
        obj.UpdateQuantity(pid, qty)

    elif ch == 4:
        pid = int(input("Enter Product ID: "))
        obj.DeleteProduct(pid)

    elif ch == 5:
        obj.printll()

    elif ch == 6:
        obj.HighestPrice()

    elif ch == 7:
        limit = int(input("Enter Quantity Limit: "))
        obj.LowStock(limit)

    elif ch == 8:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")


class Node:
    def __init__(self, pid, name, quantity, price):
        self.pid = pid
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class ProductList:
    def __init__(self):
        self.head = None

    # 1. Add a new product
    def add_product(self, pid, name, quantity, price):
        new_node = Node(pid, name, quantity, price)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next

        temp.next = new_node
        print("Product added successfully")

    # 2. Search product using Product ID
    def search_product(self, pid):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                print("Product Found")
                print(temp.pid, temp.name,
                      temp.quantity, temp.price)
                return
            temp = temp.next

        print("Product not found")

    # 3. Update product quantity
    def update_quantity(self, pid, quantity):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                temp.quantity = quantity
                print("Quantity updated")
                return
            temp = temp.next

        print("Product not found")

    # 4. Delete discontinued product
    def delete_product(self, pid):
        temp = self.head
        prev = None

        while temp is not None:
            if temp.pid == pid:

                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Product deleted")
                return

            prev = temp
            temp = temp.next

        print("Product not found")

    # 5. Display all products
    def display_products(self):
        temp = self.head

        if temp is None:
            print("No products available")
            return

        while temp is not None:
            print("ID:", temp.pid)
            print("Name:", temp.name)
            print("Quantity:", temp.quantity)
            print("Price:", temp.price)
            print("----------------")

            temp = temp.next

    # 6. Find product with highest price
    def highest_price(self):
        if self.head is None:
            print("No products available")
            return

        temp = self.head
        highest = self.head

        while temp is not None:
            if temp.price > highest.price:
                highest = temp
            temp = temp.next

        print("Highest Priced Product:")
        print(highest.pid, highest.name,
              highest.quantity, highest.price)

    # 7. Display products below specified quantity
    def low_stock(self, limit):
        temp = self.head
        found = False

        while temp is not None:
            if temp.quantity < limit:
                print(temp.pid, temp.name,
                      temp.quantity, temp.price)
                found = True

            temp = temp.next

        if not found:
            print("No low stock products")


# Main program
p = ProductList()

p.add_product(101, "Laptop", 10, 55000)
p.add_product(102, "Mouse", 5, 500)
p.add_product(103, "Keyboard", 3, 1200)
p.add_product(104, "Monitor", 8, 12000)

print("\nAll Products:")
p.display_products()

print("\nSearch Product:")
p.search_product(102)

print("\nUpdate Quantity:")
p.update_quantity(102, 15)

print("\nDelete Product:")
p.delete_product(103)

print("\nHighest Price:")
p.highest_price()

print("\nLow Stock Products:")
p.low_stock(6)

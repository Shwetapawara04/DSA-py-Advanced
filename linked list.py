# Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert element
    def insert(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Delete element
    def delete(self, data):

        temp = self.head

        if temp and temp.data == data:
            self.head = temp.next
            return

        while temp and temp.next:

            if temp.next.data == data:
                temp.next = temp.next.next
                return

            temp = temp.next

        print("Element not found")

    # Display elements
    def display(self):

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main Program
ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)

print("Linked List:")
ll.display()

ll.delete(20)

print("After deletion:")
ll.display()

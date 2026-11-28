# Stack Implementation using Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def isempty(self):
        return self.top is None

    # Insert element
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    # Remove element
    def pop(self):
        if self.isempty():
            print("Stack is empty")
            return None

        temp = self.top
        self.top = self.top.next
        return temp.data

    # Display stack
    def display(self):
        temp = self.top

        while temp:
            print(temp.data, end=" ")
            temp = temp.next

        print()


# Main Program
s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("Stack elements:")
s.display()

print("Popped:", s.pop())

print("Updated Stack:")
s.display()

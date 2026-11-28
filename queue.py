# Queue Implementation using Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def isempty(self):
        return self.front is None

    # Insert element
    def enqueue(self, data):
        new_node = Node(data)

        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    # Remove element
    def dequeue(self):
        if self.isempty():
            print("Queue is empty")
            return None

        temp = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return temp.data

    # Display queue
    def display(self):
        temp = self.front

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main Program
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Queue elements:")
q.display()

print("Removed:", q.dequeue())

print("Updated Queue:")
q.display()

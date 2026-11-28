class CircularQueue:

    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # Insert element
    def enqueue(self, data):

        if (self.rear + 1) % self.size == self.front:
            print("Queue is full")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = data

    # Remove element
    def dequeue(self):

        if self.front == -1:
            print("Queue is empty")
            return None

        data = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        return data

    # Display queue
    def display(self):

        if self.front == -1:
            print("Queue is empty")
            return

        i = self.front

        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size

        print()


# Main Program
q = CircularQueue(5)

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Circular Queue:")
q.display()

print("Removed:", q.dequeue())

q.display()

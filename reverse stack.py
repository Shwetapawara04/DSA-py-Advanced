from collections import deque

stack = [10, 20, 30, 40]

def reverse_stack(stack):

    queue = deque()

    while stack:
        queue.append(stack.pop())

    while queue:
        stack.append(queue.popleft())

    return stack


print("Original Stack:", stack)

reverse_stack(stack)

print("Reversed Stack:", stack)

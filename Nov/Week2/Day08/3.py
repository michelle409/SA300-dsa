class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return -1

        value = self.top.value
        self.top = self.top.next
        return value

    def peek(self):
        if self.top is None:
            return -1

        return self.top.value

    def is_empty(self):
        return self.top is None


stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print(stack.pop())
print(stack.peek())
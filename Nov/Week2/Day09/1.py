class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_tail(self, val):
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.val, end=" -> ")
            current = current.next

        print("None")

    # Iterative reversal
    def reverse_iterative(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous

    # Recursive reversal
    def reverse_recursive(self, current=None):
        if current is None:
            current = self.head

        if current is None or current.next is None:
            self.head = current
            return current

        new_head = self.reverse_recursive(current.next)

        current.next.next = current
        current.next = None

        return new_head


ll = LinkedList()

for value in [1, 2, 3, 4, 5]:
    ll.add_tail(value)

print("Original:")
ll.display()

ll.reverse_iterative()

print("Iterative reversal:")
ll.display()

ll.reverse_recursive()

print("Recursive reversal:")
ll.display()
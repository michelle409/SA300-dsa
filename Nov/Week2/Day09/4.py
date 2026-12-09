class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def reverse_alternate_k(head, k):
    current = head
    previous = None
    count = 0

    while current and count < k:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
        count += 1

    head.next = current

    count = 0

    while current and count < k - 1:
        current = current.next
        count += 1

    if current:
        current.next = reverse_alternate_k(current.next, k)

    return previous


def display(head):
    current = head

    while current:
        print(current.val, end=" -> ")
        current = current.next

    print("None")


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head.next.next.next.next.next = Node(6)
head.next.next.next.next.next.next = Node(7)
head.next.next.next.next.next.next.next = Node(8)

display(reverse_alternate_k(head, 2))
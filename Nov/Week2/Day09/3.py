class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def reverse_k_group(head, k):
    current = head
    count = 0

    while current and count < k:
        current = current.next
        count += 1

    if count < k:
        return head

    previous = None
    current = head

    for i in range(k):
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    head.next = reverse_k_group(current, k)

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

display(reverse_k_group(head, 2))
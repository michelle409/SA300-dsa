class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def print_reverse(head):
    if head is None:
        return

    print_reverse(head.next)
    print(head.val, end=" ")


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)

print_reverse(head)
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def reverse_between(head, left, right):
    if head is None or left == right:
        return head

    dummy = Node(0)
    dummy.next = head

    previous = dummy

    for i in range(left - 1):
        previous = previous.next

    current = previous.next

    for i in range(right - left):
        next_node = current.next
        current.next = next_node.next
        next_node.next = previous.next
        previous.next = next_node

    return dummy.next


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

display(reverse_between(head, 2, 4))
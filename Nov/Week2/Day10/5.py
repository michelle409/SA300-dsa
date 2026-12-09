class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def reorder_list(head):
    if head is None or head.next is None:
        return head

    # Find middle
    slow = head
    fast = head

    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # Reverse second half
    second = slow.next
    slow.next = None

    previous = None
    current = second

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    # Merge both halves
    first = head
    second = previous

    while second:
        first_next = first.next
        second_next = second.next

        first.next = second
        second.next = first_next

        first = first_next
        second = second_next

    return head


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

reorder_list(head)
display(head)
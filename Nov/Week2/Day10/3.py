class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def remove_nth(head, n):
    dummy = Node(0)
    dummy.next = head

    fast = dummy
    slow = dummy

    for i in range(n):
        fast = fast.next

    while fast.next:
        fast = fast.next
        slow = slow.next

    slow.next = slow.next.next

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

head = remove_nth(head, 2)
display(head)
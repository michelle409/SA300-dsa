class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def nth_from_end(head, n):
    fast = head
    slow = head

    for i in range(n):
        if fast is None:
            return None
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    return slow


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
head.next.next.next.next = Node(50)

result = nth_from_end(head, 2)

if result:
    print(result.val)
else:
    print("Invalid position")
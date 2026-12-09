class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def insert_at_position(head, position, value):
    new_node = Node(value)

    if position < 0:
        return head

    if position == 0:
        new_node.next = head
        return new_node

    current = head
    index = 0

    while current and index < position - 1:
        current = current.next
        index += 1

    if current is None:
        return head

    new_node.next = current.next
    current.next = new_node

    return head


def display(head):
    current = head

    while current:
        print(current.value, end=" -> ")
        current = current.next

    print("None")


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

head = insert_at_position(head, 1, 15)

display(head)
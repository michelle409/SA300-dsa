class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_head(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = self.tail = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def add_tail(self, value):
        new_node = Node(value)

        if self.tail is None:
            self.head = self.tail = new_node
            return

        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def display_forward(self):
        current = self.head

        while current:
            print(current.value, end=" <-> ")
            current = current.next

        print("None")

    def display_backward(self):
        current = self.tail

        while current:
            print(current.value, end=" <-> ")
            current = current.prev

        print("None")


dll = DoublyLinkedList()

dll.add_head(20)
dll.add_head(10)
dll.add_tail(30)

dll.display_forward()
dll.display_backward()
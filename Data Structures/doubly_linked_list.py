class node:
    def __init__(self, data=None, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next

    def get_data(self):
        return self.data

    def set_data(self, data):
        self.data = data

    def get_next(self):
        return self.next

    def set_next(self, next):
        self.next = next

    def get_prev(self):
        return self.prev

    def set_prev(self, prev):
        self.prev = prev


class doubly_linked_list:
    def __init__(self, head=None, tail=None):
        self.head = node()
        self.tail = node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def display(self):
        elements = []
        current = self.head.next

        while current.next != None:
            elements.append(current.data)
            current = current.next

        print(elements)

    def display_reverse(self):
        elements = []
        current = self.tail.prev

        while current.prev != None:
            elements.append(current.data)
            current = current.prev

        print(elements)

    def len(self):
        index = 0
        current = self.head.next
        while current.next is not None:
            current = current.next
            if current is not None:
                index += 1

        return index

    def get(self, index):

        current = self.head.next
        for i in range(index):
            current = current.next

        return current.data

    def insert_beginning(self, data):
        new_node = node(data, prev=self.head)
        new_node.next = self.head.next
        self.head.next.prev = new_node
        self.head.next = new_node

    def insert_last(self, data):
        new_node = node(data, next=self.tail)
        new_node.prev = self.tail.prev
        self.tail.prev.next = new_node
        self.tail.prev = new_node

    def erase(self, index):
        current = self.head.next

        if index >= self.len() or index < 0:
            return None

        for i in range(index):
            current = current.next

        current.prev.next = current.next
        current.next.prev = current.prev


my_list = doubly_linked_list()

my_list.display()

my_list.insert_beginning(1)
my_list.insert_beginning(2)
my_list.insert_beginning(3)
my_list.insert_beginning(4)
my_list.insert_last(0)
my_list.display()


'''
print("Element at second index is", my_list.get(2))

my_list.insert_beginning(10)
my_list.insert_beginning(11)
my_list.display()
'''

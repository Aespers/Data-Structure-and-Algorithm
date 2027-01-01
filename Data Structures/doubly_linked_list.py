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

    def display(self):
        elements = []
        current = self.head

        while current.next != None:
            current = current.next
            elements.append(current.data)

        print(elements)

    def insert_beginning(self, data):
        new_node = node(data, prev=self.head)
        new_node.next = self.head.next
        self.head.next = new_node

    def inset_last(self, data):
        new_node = node(data, next=self.tail)
        self.tail.prev.next = new_node
        self.tail.prev = new_node


head = tail = node(1)


my_list = doubly_linked_list()

my_list.display()

my_list.insert_beginning(1)
my_list.insert_beginning(2)
my_list.insert_beginning(3)
my_list.insert_beginning(4)
my_list.display()


'''
print("Element at second index is", my_list.get(2))

my_list.insert_beginning(10)
my_list.insert_beginning(11)
my_list.display()
'''

class Node:
    # Creating a node class
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return self.data


class LinkedList:
    # Creating a linked list
    def __init__(self):
        self.head = Node()

    def append(self, data):
        """
        Function to add a new node, adds the new node at the end of the linked list
        """

        # First create the new node using the node class created earlier
        new_node = Node(data)
        current = self.head

        # If the linked list is not empty, go to the next node, until it reaches the end of the linked list.
        while current.next != None:
            current = current.next

        current.next = new_node

    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head.next
        self.head.next = new_node

    def len(self):
        current = self.head
        amount = 0

        while current.next != None:
            amount += 1
            current = current.next

        return amount

    def display(self):
        elements = []
        current = self.head

        while current.next != None:
            current = current.next
            elements.append(current.data)

        print(elements)

    def get(self, index):

        if index >= self.len() or index < 0:
            print("ERROR")
            return None

        current_index = 0
        current_node = self.head.next

        while current_index != index:
            current_index += 1
            current_node = current_node.next

        return current_node.data

    def erase(self, index):
        '''
        current_index = 0
        current_node = self.head.next

        if index >= self.len():
            print("The linked list does not contain that many objects")
            return None

        while current_index != index:
            current_index += 1
            last_node = current_node
            current_node = current_node.next

        if current_index == index:
            last_node.next = current_node.next

        '''

        current_node = self.head

        if index >= self.len() or index < 0:
            return None

        # Finds the index with a loop. Current node find the element before the index since the head is a dummy node.
        for i in range(index):
            current_node = current_node.next

        current_node.next = current_node.next.next


my_list = LinkedList()

my_list.display()

my_list.append(1)
my_list.append(2)
my_list.append(3)
my_list.append(4)
my_list.display()

print("Element at second index is", my_list.get(2))

my_list.insert_beginning(10)
my_list.insert_beginning(11)
my_list.display()

my_list.get(2)

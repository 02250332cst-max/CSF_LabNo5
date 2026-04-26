# ── Node Class ──────────────────────────────────────────────
 
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
 
 
# ── LinkedList Class ─────────────────────────────────────────
 
class LinkedList:
    def __init__(self):
        self.head = None
 
    # ── Task 5 Operations ───────────────────────────────────
 
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
 
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
 
    def delete_node(self, data):
        if self.head is None:
            print("List is empty.")
            return
 
        # If head holds the data
        if self.head.data == data:
            self.head = self.head.next
            return
 
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
 
        print(f"Element {data} not found in the list.")
 
    def search(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
 
    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        elements.append("None")
        print(" -> ".join(elements))
 
    # ── Task 6 Manipulation Functions ───────────────────────
 
    def count_nodes(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
 
    def find_middle(self):
        """Uses the slow/fast pointer technique."""
        if self.head is None:
            return None
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data
 
    def reverse_list(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
 
 
# ── Demo: Task 5 ────────────────────────────────────────────
print("=" * 45)
print("    TASK 5: Singly Linked List Operations")
print("=" * 45)
 
ll = LinkedList()
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
 
print("Linked List:")
ll.display()
 
ll.insert_at_beginning(5)
print("\nAfter inserting 5 at beginning:")
ll.display()
 
ll.delete_node(20)
print("\nAfter deleting 20:")
ll.display()
 
print("\nSearch 30:")
if ll.search(30):
    print("Element found")
else:
    print("Element not found")
 
print("\nSearch 20:")
if ll.search(20):
    print("Element found")
else:
    print("Element not found")
 
 
# ── Demo: Task 6 ────────────────────────────────────────────
print("\n" + "=" * 45)
print("    TASK 6: List Manipulation Functions")
print("=" * 45)
 
ll2 = LinkedList()
ll2.insert_at_end(10)
ll2.insert_at_end(20)
ll2.insert_at_end(30)
ll2.insert_at_end(40)
 
print("Initial Linked List:")
ll2.display()
 
print(f"\nNumber of nodes: {ll2.count_nodes()}")
print(f"Middle element: {ll2.find_middle()}")
 
ll2.reverse_list()
print("\nReversed list:")
ll2.display()
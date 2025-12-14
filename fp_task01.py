# Лемешок Костянтин. Фінальний проєкт з курсу "Алгоритми та структури даних"

# Завдання 1. Структури даних. Сортування. Робота з однозв'язним списком

# Для реалізації однозв'язного списку (приклад реалізації можна взяти з конспекту) необхідно:
# - написати функцію, яка реалізує реверсування однозв'язного списку, змінюючи посилання між вузлами;
# - розробити алгоритм сортування для однозв'язного списку, наприклад, сортування вставками або злиттям;
# - написати функцію, що об'єднує два відсортовані однозв'язні списки в один відсортований список.

# Критерії прийняття
# - Реалізовано функцію реверсування однозв'язного списку, яка змінює посилання між вузлами. Код виконується.
# - Програмно реалізовано алгоритм сортування (функцію) для однозв'язного списку. Код виконується.
# - Реалізовано функцію, що об'єднує два відсортовані однозв'язні списки в один відсортований список. Код виконується.


# --- LinkedList Implementation, taken from the Compendium ---
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head # type: ignore
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node # type: ignore

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Previous node does not exist.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node # type: ignore

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next # type: ignore
        cur = None

    def search_element(self, data: int) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # --- SUBTASK 1: Reverse List ---
    def reverse(self):
        """
        Reverses the linked list in-place by changing pointers.
        """
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev. # type: ignore
            prev = current
            current = next_node
        self.head = prev

    # --- SUBTASK 2: Sort List (Merge Sort) ---
    def sort(self):
        """
        Method to sort the linked list using Merge Sort.
        """
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        """
        Recursive helper function for Merge Sort.
        """
        # Base case: if head is None or there is only one element
        if head is None or head.next is None:
            return head

        # Split the list into two halves
        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None  # Break the link

        # Apply merge sort to both halves
        left = self._merge_sort(head)
        right = self._merge_sort(next_to_middle)

        # Merge the sorted halves
        sorted_list = self._sorted_merge(left, right)
        return sorted_list

    def _get_middle(self, head):
        """
        Helper to find the middle of the list using slow/fast pointers.
        """
        if head is None:
            return head

        slow = head
        fast = head

        # Move fast by 2 and slow by 1
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next
            
        return slow

    def _sorted_merge(self, a, b):
        """
        Helper to merge two sorted chains of Nodes.
        Used internally by merge_sort.
        """
        result = None
        
        # Base cases
        if a is None:
            return b
        if b is None:
            return a

        # Pick either a or b, and recur
        if a.data <= b.data:
            result = a
            result.next = self._sorted_merge(a.next, b)
        else:
            result = b
            result.next = self._sorted_merge(a, b.next)
            
        return result

# --- SUBTASK 3: Merge Two Sorted Lists (External Function) ---
def merge_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    """
    Merges two sorted LinkedList objects into a new single sorted LinkedList.
    """
    merged_list = LinkedList()
    
    # We use a dummy node to simplify the logic of building the new list
    dummy = Node(0)
    tail = dummy
    
    p1 = list1.head
    p2 = list2.head
    
    while p1 is not None and p2 is not None:
        if p1.data <= p2.data: # type: ignore
            tail.next = p1 # type: ignore
            p1 = p1.next
        else:
            tail.next = p2
            p2 = p2.next
        tail = tail.next # type: ignore
        
    # Append whatever is left
    if p1 is not None:
        tail.next = p1 # type: ignore
    elif p2 is not None:
        tail.next = p2 # type: ignore
        
    # The head of the new list is the next of dummy
    merged_list.head = dummy.next
    return merged_list


# --- Test the implementation ---
if __name__ == "__main__":
    print("--- 1. Testing Reverse ---")
    ll = LinkedList()
    ll.insert_at_end(1)
    ll.insert_at_end(2)
    ll.insert_at_end(3)
    ll.insert_at_end(4)
    print("Original:")
    ll.print_list()
    
    ll.reverse()
    print("Reversed:")
    ll.print_list()

    print("\n--- 2. Testing Sort ---")
    ll_unsorted = LinkedList()
    data_points = [4, 2, 1, 3, 5, -1]
    for d in data_points:
        ll_unsorted.insert_at_end(d)
        
    print("Unsorted:")
    ll_unsorted.print_list()
    
    ll_unsorted.sort()
    print("Sorted:")
    ll_unsorted.print_list()

    print("\n--- 3. Testing Merge of Two Sorted Lists ---")
    l1 = LinkedList()
    l1.insert_at_end(1)
    l1.insert_at_end(3)
    l1.insert_at_end(5)
    print("List 1 (Sorted):")
    l1.print_list()

    l2 = LinkedList()
    l2.insert_at_end(2)
    l2.insert_at_end(4)
    l2.insert_at_end(6)
    print("List 2 (Sorted):")
    l2.print_list()

    merged = merge_sorted_lists(l1, l2)
    print("Merged List:")
    merged.print_list()
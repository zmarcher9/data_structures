# Node class representing a process in the circular linked list
class Node:
    def __init__(self, pid, burst_time):
        self.pid = pid  # Process ID
        self.burst_time = burst_time  # Remaining burst time
        self.next = None  # Pointer to the next node

# Circular linked list to manage processes
class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Add a new process to the circular list
    def append(self, pid, burst_time):
        new_node = Node(pid, burst_time)
        if not self.head:
            self.head = new_node
            new_node.next = self.head  # Point to itself (single node)
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head

    # Remove a node from the list
    def remove(self, node):
        if self.head == self.head.next:  # Only one node
            self.head = None
            return
        prev = self.head
        while prev.next != node:
            prev = prev.next
        if node == self.head:  # If removing head, update it
            self.head = self.head.next
        prev.next = node.next

    # Check if list is empty
    def is_empty(self):
        return self.head is None

    # Display remaining burst times of all processes
    def display(self):
        if not self.head:
            return
        print("Processes in the list:")
        temp = self.head
        while True:
            print(f"Process {temp.pid}: Remaining Burst Time = {temp.burst_time}")
            temp = temp.next
            if temp == self.head:
                break

# Round Robin scheduler function
def round_robin_scheduler(processes, quantum):
    cll = CircularLinkedList()
    for pid, bt in processes:
        cll.append(pid, bt)

    cll.display()
    print("Starting Round Robin Scheduling:")
    time = 0
    current = cll.head

    while not cll.is_empty():
        print(f"Time: {time}, Processing PID: {current.pid}")
        if current.burst_time > quantum:
            current.burst_time -= quantum  # Reduce burst time
            print(f"Process {current.pid} now has {current.burst_time} units remaining.")
            time += quantum
            current = current.next  # Move to next process
        else:
            time += current.burst_time  # Finish this process
            print(f"Process {current.pid} completed.")
            cll.remove(current)
            current = current.next if not cll.is_empty() else None

    print(f"All processes completed.\nTotal time: {time}")

# Example Input
processes = [(1, 10), (2, 5), (3, 8)]
quantum_time = 4
round_robin_scheduler(processes, quantum_time)

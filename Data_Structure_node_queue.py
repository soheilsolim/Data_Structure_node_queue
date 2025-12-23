class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = new_node
            self.rear = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            new_node.prev = self.rear
            new_node.next = self.front
            self.rear.next = new_node
            self.front.prev = new_node
            self.rear = new_node
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty!")
            return None
        removed_data = self.front.data
        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front
            self.front.prev = self.rear
        self.count -= 1
        return removed_data

    def display(self):
        if self.is_empty():
            print("Queue is empty!")
            return
        current = self.front
        print("Circular Queue:", end=" ")
        while True:
            print(current.data, end=" ")
            current = current.next
            if current == self.front:
                break
        print()

    def show(self):
        self.display()  # Alias for display method

    def find(self, target_data):
        if self.is_empty():
            print("Queue is empty!")
            return None
        current = self.front
        while True:
            if current.data == target_data:
                print(f"Found: {target_data}")
                return current
            current = current.next
            if current == self.front:
                break
        print(f"Node with data {target_data} not found.")
        return None

    def add_first(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.front = new_node
            self.rear = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            new_node.next = self.front
            new_node.prev = self.rear
            self.front.prev = new_node
            self.rear.next = new_node
            self.front = new_node
        self.count += 1

    def add_last(self, data):
        self.enqueue(data)

    def add_after(self, target_data, data):
        if self.is_empty():
            print("Queue is empty!")
            return
        current = self.front
        while True:
            if current.data == target_data:
                new_node = Node(data)
                new_node.prev = current
                new_node.next = current.next
                current.next.prev = new_node
                current.next = new_node
                if current == self.rear:
                    self.rear = new_node
                self.count += 1
                return
            current = current.next
            if current == self.front:
                break
        print(f"Node with data {target_data} not found.")

    def del_first(self):
        if self.is_empty():
            print("Queue is empty!")
            return
        self.dequeue()

    def del_last(self):
        if self.is_empty():
            print("Queue is empty!")
            return
        if self.front == self.rear:
            self.dequeue()
        else:
            removed_data = self.rear.data
            self.rear = self.rear.prev
            self.rear.next = self.front
            self.front.prev = self.rear
            self.count -= 1
            print(f"Removed last element: {removed_data}")

    def del_after(self, target_data):
        if self.is_empty():
            print("Queue is empty!")
            return
        current = self.front
        while True:
            if current.data == target_data:
                if current.next == self.front:
                    print("No node to delete after the target.")
                    return
                removed_data = current.next.data
                if current.next == self.rear:
                    self.rear = current
                current.next = current.next.next
                current.next.prev = current
                self.count -= 1
                print(f"Removed node after {target_data}: {removed_data}")
                return
            current = current.next
            if current == self.front:
                break
        print(f"Node with data {target_data} not found.")

    def delete(self, target_data):
        if self.is_empty():
            print("Queue is empty!")
            return
        current = self.front
        while True:
            if current.data == target_data:
                if current == self.front:
                    self.dequeue()
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                    if current == self.rear:
                        self.rear = current.prev
                self.count -= 1
                print(f"Removed node: {target_data}")
                return
            current = current.next
            if current == self.front:
                break
        print(f"Node with data {target_data} not found.")

if __name__ == "__main__":
    
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5)+ 1):
            if n % i == 0:
                return False
        return True        
    
    def function(queue):
        temp = queue.front
        temp2 = queue.rear
        while temp!=temp2:
            if is_prime(temp.data):
                print(f"{temp.data} aval hast")
            else:
                print(f"{temp.data} aval nist")
            temp = temp.next
           
           
    queue = CircularQueue()
    numbers = [2,4,7,10,13,15]
    for num in numbers:
        queue.enqueue(num)
    function(queue)    
        
    # queue.enqueue(1)
    # queue.enqueue(2)
    # queue.enqueue(3)
    # queue.display()
    
    # queue.add_first(0)
    # queue.display()
    
    # queue.add_last(4)
    # queue.display()
    
    # queue.add_after(2, 2.5)
    # queue.display()
    
    # queue.find(2.5)  
    # queue.find(5)    
    
    # queue.del_first()
    # queue.display()
    
    # queue.del_last()
    # queue.display()
    
    # queue.del_after(2)
    # queue.display()
    
    # queue.delete(2)
    # queue.display()

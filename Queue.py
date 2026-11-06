# Initializing class for encapsulation of queue operations, also allows for the creation of multiple queue objects if required
class queue:
    def __init__(self, size):
        self.size = size  # size of the queue
        self.items = []   # list to store queue items

    # enqueue operation to add an item to the top of the queue
    def enqueue(self, item):
        if len(self.items) == self.size:
            return False
        else:
            self.items.append(item)
            return True

    # dequeue operation to remove an item from the top of the queue
    def dequeue(self):
        if not self.items:
            print("queue is empty.")
        else:
            return self.items.pop(0)

    # Peek operation to return the top item of the queue without dequeueping it
    def peek(self):
        if not self.items:
            print("queue is empty.")
        else:
            return self.items[-1]

    # Display operation to print the entire queue
    def display(self):
        if self.isempty():
            return "Empty queue."
        else:
            for item in self.items:
                print(item, end=" ")
            print()

    # isfull operation to check if the queue is full
    def isfull(self):
        return len(self.items) == self.size

    # isempty operation to check if the queue is empty
    def isempty(self):
        return not self.items

def main():
    # Validate the input to ensure it's positive
    while True:
        # Try catch block to handle non integer inputs
        try:
            # Create a queue object and ask for input to define the queue size
            queue_size = int(input("Enter the queue size: "))
            # Break the loop if the input is a positive integer
            if queue_size > 0:
                break
            else:
                print("queue size must be a positive integer, please re-enter.")
        except ValueError:
            print("Enter a valid integer for the queue size.")

    # Create a queue object with the validated queue size
    my_queue = queue(queue_size)

    # Define a dictionary to map method names to their respective methods
    # Used dictionary dispather instead of switch case to avoid repetitive and rigid implementation
    dispatcher = {
        'enqueue': my_queue.enqueue,
        'dequeue': my_queue.dequeue,
        'peek': my_queue.peek,
        'display': my_queue.display,
        'isfull': my_queue.isfull,
        'isempty': my_queue.isempty
    }

    while True:
        # Ask the user to enter a method name to perform an operation on the queue
        operation = input("Enter an operation (enqueue/dequeue/peek/display/isfull/isempty): ")

        # Exit operation to break the loop and exit the program
        if operation == 'exit':
            print("Exiting program.")
            break

        # Dispatch the chosen operation
        if operation in dispatcher:
            # Handle enqueue operation seperately since it has a parameter to be passed
            if operation == 'enqueue':
                item = input("Enter the item to be enqueueed: ")
                if dispatcher[operation](item):
                    print(f"enqueueed {item} to the queue.")
                else:
                    # Handle overflow
                    print("queue is full. Cannot enqueue:", item)
                continue

            # Execute the selected operation other than enqueue and print the result accordingly
            result = dispatcher[operation]()
            if result is not None: 
                print("Result:", result)

        else:
            # Print error for any invalid operations
            print("Invalid operation.")

# So that lib import does not include main function
if __name__ == "__main__":
    main()
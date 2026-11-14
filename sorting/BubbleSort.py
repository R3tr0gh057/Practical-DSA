# Bubble Sort interactive CLI using dictionary dispatch

class BubbleSorter:
    def __init__(self):
        self.passes = 0
        self.swaps = 0

    # Reset pass and swap counters
    def reset_stats(self):
        self.passes = 0
        self.swaps = 0

    # Sort a copy of input list with early exit optimization
    def sort(self, arr, descending=False):
        data = arr[:]
        self.reset_stats()
        n = len(data)

        for i in range(n - 1):
            self.passes += 1
            swapped = False
            for j in range(n - 1 - i):
                should_swap = data[j] < data[j + 1] if descending else data[j] > data[j + 1]
                if should_swap:
                    data[j], data[j + 1] = data[j + 1], data[j]
                    self.swaps += 1
                    swapped = True
            if not swapped:
                break

        return data


def read_numbers():
    while True:
        tokens = input("Enter space-separated integers: ").strip().split()
        if not tokens:
            print("Enter at least one integer.")
            continue
        try:
            return [int(t) for t in tokens]
        except ValueError:
            print("Invalid input. Enter integers only.")


def handle_asc(sorter):
    nums = read_numbers()
    res = sorter.sort(nums, descending=False)
    print(f"Ascending: {res} | Passes: {sorter.passes} | Swaps: {sorter.swaps}")


def handle_desc(sorter):
    nums = read_numbers()
    res = sorter.sort(nums, descending=True)
    print(f"Descending: {res} | Passes: {sorter.passes} | Swaps: {sorter.swaps}")


def main():
    sorter = BubbleSorter()
    # Dictionary dispatch for clean command routing
    dispatcher = {
        "asc": handle_asc,
        "desc": handle_desc,
    }

    while True:
        cmd = input("\nSort order (asc/desc/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions_or_dispatch(dispatcher):
            dispatcher[cmd](sorter)
        else:
            print("Invalid command.")


def actions_or_dispatch(d):
    return d


if __name__ == "__main__":
    main()
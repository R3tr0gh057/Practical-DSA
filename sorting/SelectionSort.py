# Selection Sort interactive CLI using dictionary dispatch

class SelectionSorter:
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

    # Reset run metrics
    def reset_stats(self):
        self.comparisons = 0
        self.swaps = 0

    # Sort a copy of input list
    def sort(self, arr, descending=False):
        data = arr[:]
        self.reset_stats()
        n = len(data)

        for i in range(n - 1):
            target_idx = i
            for j in range(i + 1, n):
                self.comparisons += 1
                is_better = data[j] > data[target_idx] if descending else data[j] < data[target_idx]
                if is_better:
                    target_idx = j

            if target_idx != i:
                data[i], data[target_idx] = data[target_idx], data[i]
                self.swaps += 1

        return data


def read_int_list():
    while True:
        tokens = input("Enter space-separated integers: ").strip().split()
        if not tokens:
            print("Enter at least one integer.")
            continue
        try:
            return [int(t) for t in tokens]
        except ValueError:
            print("Invalid input. Enter integers only.")


def run_asc(sorter):
    nums = read_int_list()
    res = sorter.sort(nums, descending=False)
    print(f"Ascending: {res} | Comparisons: {sorter.comparisons} | Swaps: {sorter.swaps}")


def run_desc(sorter):
    nums = read_int_list()
    res = sorter.sort(nums, descending=True)
    print(f"Descending: {res} | Comparisons: {sorter.comparisons} | Swaps: {sorter.swaps}")


def main():
    sorter = SelectionSorter()
    # Dictionary dispatch for clean command routing
    actions = {
        "asc": run_asc,
        "desc": run_desc,
    }

    while True:
        cmd = input("\nSort order (asc/desc/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](sorter)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
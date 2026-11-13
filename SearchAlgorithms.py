# Search utilities interactive CLI using dictionary dispatch

class SearchEngine:
    def __init__(self):
        pass

    # Return first index of target or -1 if absent
    def linear_search_first(self, arr, target):
        for idx, val in enumerate(arr):
            if val == target:
                return idx
        return -1

    # Return all indices where target appears
    def linear_search_all(self, arr, target):
        return [idx for idx, val in enumerate(arr) if val == target]

    # Find minimum element in a rotated sorted array using binary search
    def find_min_rotated(self, nums):
        if not nums:
            raise ValueError("Array cannot be empty.")

        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                right = mid
            else:
                right -= 1

        return nums[left]

    # Search for target in a rotated sorted array; returns index or -1
    def search_rotated(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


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


def read_target():
    while True:
        try:
            return int(input("Enter target value: ").strip())
        except ValueError:
            print("Invalid target. Enter an integer.")


def op_linear(engine):
    arr = read_int_list()
    target = read_target()
    first = engine.linear_search_first(arr, target)
    all_idx = engine.linear_search_all(arr, target)
    print(f"First index: {first} | All indices: {all_idx}")


def op_rot_min(engine):
    arr = read_int_list()
    try:
        print("Rotated array minimum:", engine.find_min_rotated(arr))
    except ValueError as err:
        print(f"Error: {err}")


def op_rot_search(engine):
    arr = read_int_list()
    target = read_target()
    print("Target index (-1 if absent):", engine.search_rotated(arr, target))


def main():
    engine = SearchEngine()
    # Dictionary dispatch for clean command routing
    actions = {
        "linear": op_linear,
        "rot_min": op_rot_min,
        "rot_search": op_rot_search,
    }

    while True:
        cmd = input("\nSearch mode (linear/rot_min/rot_search/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](engine)
        else:
            print("Invalid mode.")


if __name__ == "__main__":
    main()
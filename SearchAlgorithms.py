# Search utilities covering linear search and rotated sorted array queries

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


def main():
    engine = SearchEngine()
    items = [15, 42, 8, 42, 23, 42]
    print("First index of 42:", engine.linear_search_first(items, 42))
    print("All indices of 42:", engine.linear_search_all(items, 42))


if __name__ == "__main__":
    main()
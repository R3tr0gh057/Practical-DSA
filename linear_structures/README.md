# Linear Structures

Sequential data structures and linear scan/validation workflows focused on predictable ordering, bounds enforcement, and clean command dispatch.

## Modules

### `Stack.py`
- **Core Mechanics:** LIFO stack built on Python lists (`append` and `pop`) with explicit capacity checking (`isfull`, `isempty`) and top-element inspection.
- **Design & Trade-Offs:** Operating at the end of a dynamic array keeps push/pop operations amortized $O(1)$ without shifting elements, while dictionary dispatch keeps CLI routing clean.

### `Queue.py`
- **Core Mechanics:** Bounded queue class (`queue`) supporting `enqueue`, `dequeue`, `peek`, `display`, `isfull`, and `isempty` behind a dictionary dispatcher and positive-size input validation.
- **Design & Trade-Offs:** Encapsulates capacity and item storage per instance so multiple independent queues can coexist, guarded by `if __name__ == "__main__":` for safe module imports.

### `ValidParentheses.py`
- **Core Mechanics:** `BracketValidator` uses a closing-to-opening bracket map and stack to verify balanced `()`, `[]`, and `{}` pairs across single or batch inputs.
- **Design & Trade-Offs:** Separates single-expression and batch evaluation into dictionary-dispatched CLI actions, ignoring non-bracket characters while catching mismatches early.

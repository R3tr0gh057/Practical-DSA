# Miscellaneous Utilities

Multi-purpose modules grouping related helper operations behind clean classes and dictionary-dispatched CLIs.

## Modules

### `MathStringOps.py`
- **Core Mechanics:** Separates `MathOperations` (GCD-based LCM and even/odd counts) and `StringOperations` (punctuation stripping) under a dictionary-dispatched interactive CLI.
- **Design & Trade-Offs:** Keeps unrelated math and string helpers organized by responsibility with input validation loops and modular entry points for reuse.

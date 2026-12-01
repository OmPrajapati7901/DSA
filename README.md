# DSA Guides (Python)

Study guides for data structures and algorithms patterns in Python. Each guide is available as Markdown (readable directly on GitHub, with every figure as an image) and as the original PDF.

| Guide | Markdown | PDF |
|---|---|---|
| Arrays and Strings in Python | [Read](markdown/Arrays_and_Strings_in_Python.md) | [PDF](PDFs/Arrays_and_Strings_in_Python.pdf) |
| Backtracking in Python | [Read](markdown/Backtracking_in_Python.md) | [PDF](PDFs/Backtracking_in_Python.pdf) |
| Binary Search in Python | [Read](markdown/Binary_Search_in_Python.md) | [PDF](PDFs/Binary_Search_in_Python.pdf) |
| Binary Tree BST Python Guide | [Read](markdown/Binary_Tree_BST_Python_Guide.md) | [PDF](PDFs/Binary_Tree_BST_Python_Guide.pdf) |
| Dynamic Programming Python Guide | [Read](markdown/Dynamic_Programming_Python_Guide.md) | [PDF](PDFs/Dynamic_Programming_Python_Guide.pdf) |
| Graphs in Python Complete Guide | [Read](markdown/Graphs_in_Python_Complete_Guide.md) | [PDF](PDFs/Graphs_in_Python_Complete_Guide.pdf) |
| Linked List Technique in Python | [Read](markdown/Linked_List_Technique_in_Python.md) | [PDF](PDFs/Linked_List_Technique_in_Python.pdf) |
| Prefix Sum Python Guide | [Read](markdown/Prefix_Sum_Python_Guide.md) | [PDF](PDFs/Prefix_Sum_Python_Guide.pdf) |
| Probability and Combinatorics in Python | [Read](markdown/Probability_and_Combinatorics_in_Python.md) | [PDF](PDFs/Probability_and_Combinatorics_in_Python.pdf) |
| Sliding Window Python | [Read](markdown/Sliding_Window_Python.md) | [PDF](PDFs/Sliding_Window_Python.pdf) |
| Stack and Monotonic Stack Python Guide | [Read](markdown/Stack_and_Monotonic_Stack_Python_Guide.md) | [PDF](PDFs/Stack_and_Monotonic_Stack_Python_Guide.pdf) |
| Two Pointers Complete DSA Guide | [Read](markdown/Two_Pointers_Complete_DSA_Guide.md) | [PDF](PDFs/Two_Pointers_Complete_DSA_Guide.pdf) |
| heap priority queue python | [Read](markdown/heap_priority_queue_python.md) | [PDF](PDFs/heap_priority_queue_python.pdf) |

## Layout

- `markdown/` — one `.md` file per guide; figures are in `markdown/images/<guide>/`
- `PDFs/` — the original PDF guides
- `tools/pdf_to_markdown.py` — the script that produced `markdown/` from `PDFs/` (needs `pip install pymupdf4llm`; run `python tools/pdf_to_markdown.py markdown PDFs/*.pdf`)

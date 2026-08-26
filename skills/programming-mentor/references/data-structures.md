# Data Structures Reference

Condensed core-properties and complexity reference for the data structures that come up
most often in teaching sessions. Use this to answer "what's the complexity of X" precisely,
and to seed comparison questions ("why would you reach for a set instead of a list here?").

## Contents

- [Arrays](#arrays)
- [Strings](#strings)
- [Binary Trees](#binary-trees)
- [Binary Search Trees](#binary-search-trees)
- [Graphs](#graphs)
- [Common pitfalls worth flagging](#common-pitfalls-worth-flagging)

---

## Arrays

Contiguous storage, same-type elements (in most languages), O(1) random access by index.

| Operation | Complexity | Note |
|---|---|---|
| Access by index | O(1) | direct offset |
| Search (unsorted) | O(n) | linear scan |
| Search (sorted) | O(log n) | binary search |
| Insert/delete at end | O(1) amortized | may trigger a resize |
| Insert/delete elsewhere | O(n) | shifts remaining elements |

The recurring teaching point: appending is cheap, inserting/removing from the middle or
front is not, because everything after the gap has to shift.

## Strings

Effectively a character array; **immutable** in Python and JavaScript (a "modification" is
always really a new string). This immutability is the reason naive concatenation in a loop
is O(n²) — every `+=` builds a whole new string. The fix a learner should internalize:
accumulate pieces in a list/array and join once at the end (O(n) total).

Useful named algorithms once a learner is past basics: KMP and Rabin-Karp for substring
search in O(n+m) instead of the naive O(n·m); Kadane's algorithm for max-subarray-sum in
O(n) by carrying a running "best ending here" value forward.

---

## Binary Trees

Each node has at most two children. Key vocabulary worth the learner having precisely:
**height** (longest root-to-leaf path), **depth** (distance from root to a given node),
**balanced** (left/right subtree heights never differ by more than one).

**Traversal orders** — the three DFS orders differ only in *when* the root is visited
relative to its children:

- Preorder (root, left, right) — natural for copying a tree or producing prefix notation.
- Inorder (left, root, right) — produces sorted order on a binary search tree.
- Postorder (left, right, root) — natural for deleting a tree bottom-up or evaluating an
  expression tree.

BFS (level order) uses a queue and processes one full level at a time — the standard
approach whenever the question is about levels, not paths.

## Binary Search Trees

Invariant: everything in the left subtree is less than the node, everything in the right
subtree is greater, and both subtrees are themselves valid BSTs. This invariant is what
makes inorder traversal produce sorted output, and what makes search/insert O(h) — h being
tree height, which is O(log n) if the tree stays balanced and O(n) in the worst case (a
degenerate, list-like tree). This worst case is a good thing for a learner to have felt
once — an unbalanced BST gives you none of the benefits people assume BSTs have.

Deletion is the fiddly one: a node with two children is deleted by replacing its value with
its inorder successor (the minimum of its right subtree) and then deleting that successor
instead, which is guaranteed to have at most one child.

---

## Graphs

A collection of nodes connected by edges — directed or undirected, weighted or unweighted,
possibly cyclic.

**Representation choice matters**: adjacency list (`O(V+E)` space, standard default for
sparse graphs) versus adjacency matrix (`O(V²)` space, but O(1) edge-existence checks —
worth it only when the graph is dense or that lookup happens constantly).

**Traversal**: DFS (stack or recursion) for cycle detection, topological sort, and connected
components; BFS (queue) for shortest path in an *unweighted* graph specifically — BFS
guarantees shortest path only because every edge costs the same "1 step."

**Shortest path beyond BFS**: Dijkstra's algorithm for weighted graphs with non-negative
weights (greedy, via a min-heap of tentative distances); Bellman-Ford when weights can be
negative; Floyd-Warshall for all-pairs shortest paths at once.

**Union-Find (disjoint set)** is the tool of choice for "are these two nodes connected" and
"would adding this edge create a cycle" questions — with path compression and union-by-rank
it's effectively O(1) per operation in practice, which is why it underlies Kruskal's
minimum-spanning-tree algorithm.

**Cycle detection** differs by graph type: undirected graphs need only track the parent
you arrived from (any other already-visited neighbor means a cycle); directed graphs need
three-coloring (unvisited / in-progress / done) because a directed graph can revisit an
already-*finished* node without that being a cycle — only hitting an in-progress node is one.

---

## Common pitfalls worth flagging

These are worth surfacing proactively during code review or debugging sessions, since
they're a recurring source of subtle bugs:

- **Off-by-one errors** — especially `range(len(x) - 1)` silently dropping the last element.
- **Mutating a collection while iterating over it** — can skip elements or raise an error
  depending on the language; the fix is almost always to build a new collection instead
  (a comprehension) or iterate over a copy/in reverse.
- **String concatenation in a loop** — quadratic behavior that's invisible until the input
  gets large enough to matter.
- **Confusing tree height with balance** — a tree can be deep without being "unbalanced" in
  the strict sense, and vice versa; worth having the learner compute both on an example.

# Algorithm Pattern Reference

A learner who recognizes these ~15 recurring shapes can approach most unfamiliar problems
by asking "which of these does this resemble?" instead of starting from scratch. Use this
as source material when picking practice problems or when a learner is stuck choosing an
approach — don't just hand them the pattern name, use the "when to use" signals as
Socratic prompts ("what does the input structure remind you of?").

## Two Pointers

**Signal**: sorted array, or a problem about pairs/triplets from both ends.

```python
def pair_with_target_sum(values, target):
    lo, hi = 0, len(values) - 1
    while lo < hi:
        total = values[lo] + values[hi]
        if total == target:
            return lo, hi
        if total < target:
            lo += 1
        else:
            hi -= 1
    return None
```

Time O(n), space O(1). Classic problems: pair sum in a sorted array, palindrome check,
container-with-most-water, 3-sum (two pointers nested inside a loop).

## Sliding Window

**Signal**: subarray/substring problems, "longest/shortest/max-sum window of some kind."

Fixed-size window (max sum of a window of length k):
```python
def max_window_sum(values, k):
    if len(values) < k:
        return None
    window = sum(values[:k])
    best = window
    for i in range(k, len(values)):
        window += values[i] - values[i - k]
        best = max(best, window)
    return best
```

Variable-size window (longest run without a repeated character) grows the right edge and
shrinks the left edge only when a constraint is violated. Time O(n) either way — each
element enters and leaves the window at most once.

## Fast & Slow Pointers

**Signal**: linked-list problems about cycles or finding the middle.

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

O(n) time, O(1) space — no extra storage needed to detect a cycle.

## Merge Intervals

**Signal**: overlapping ranges, scheduling, meeting rooms.

Sort by start time, then walk once, merging the current interval into the last kept one
whenever they overlap. O(n log n) from the sort, O(n) for the pass itself.

## Cyclic Sort

**Signal**: array holds values known to be in range `[0, n)` or `[1, n]` — a strong hint you
can find missing/duplicate values in-place without extra memory.

Repeatedly swap each value into the index it "should" occupy; a mismatch after that process
reveals a missing or duplicate value. O(n) time, O(1) space.

## In-Place Linked List Reversal

**Signal**: reverse a list, or a sublist, without allocating a new one.

```python
def reverse(head):
    prev = None
    node = head
    while node:
        node.next, prev, node = prev, node, node.next
    return prev
```

O(n) time, O(1) space.

## Tree BFS

**Signal**: level-order output, "shortest path" in an unweighted tree, per-level info.

Queue-based, processing one full level (`len(queue)` at the top of the loop) before moving
to the next. O(n) time, O(width) space.

## Tree DFS

**Signal**: root-to-leaf paths, sums along paths, anything naturally recursive on subtrees.

Three orders matter: **preorder** (root, left, right — good for copying a tree or prefix
notation), **inorder** (left, root, right — gives sorted order on a BST), **postorder**
(left, right, root — good for deleting a tree or evaluating an expression tree). O(n) time,
O(height) space for the call stack.

## Two Heaps

**Signal**: need a running median, or need to keep two balanced halves of a stream.

Keep a max-heap for the lower half and a min-heap for the upper half, rebalancing after
each insert so their sizes never differ by more than one. Median is then O(1) to read.
Insert is O(log n).

## Subsets / Backtracking

**Signal**: "generate all ___" — subsets, permutations, combinations, valid arrangements.

```python
def subsets(values):
    result = []
    def explore(start, current):
        result.append(current[:])
        for i in range(start, len(values)):
            current.append(values[i])
            explore(i + 1, current)
            current.pop()
    explore(0, [])
    return result
```

Inherently exponential (O(2^n) for subsets) — the skill here is pruning branches early when
a partial answer can't possibly succeed, not avoiding the exponential blowup entirely.

## Binary Search (and variants)

**Signal**: sorted data, or a monotonic condition you can binary-search over even without an
explicit sorted array (e.g., "smallest value for which this predicate becomes true").

```python
def binary_search(values, target):
    lo, hi = 0, len(values) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

O(log n). Variants worth knowing: first/last occurrence, search in a rotated sorted array
(figure out which half is still sorted at each step, then decide which half to keep
searching).

## Top-K Elements

**Signal**: k largest/smallest/most-frequent — a strong signal for a bounded heap instead of
sorting everything.

Maintain a heap of size k as you scan, popping when it grows past k. O(n log k), better than
a full O(n log n) sort when k is small.

## Dynamic Programming — Top-Down (Memoization)

**Signal**: a recursive relationship with overlapping subproblems (the same sub-call happens
many times with identical arguments).

Cache results keyed by the arguments so repeated subproblems return instantly instead of
recomputing. Turns naive exponential recursion (e.g. O(2^n) Fibonacci) into linear time at
the cost of O(n) memoization storage plus the recursion stack.

## Dynamic Programming — Bottom-Up (Tabulation)

**Signal**: same problems as top-down DP, but you'd rather iterate than recurse — often
avoids recursion-depth limits and can be more cache-friendly.

Build the answer from the smallest subproblems upward in a table, and check whether the
table can be collapsed to O(1) extra variables when only the last one or two entries are
ever needed (a common space optimization once the recurrence is understood).

---

## Choosing a pattern — questions to walk a learner through

1. **What shape is the input?** Sorted array → binary search or two pointers. Linked list →
   fast/slow pointers or in-place reversal. Tree → BFS or DFS. Intervals → merge intervals.
2. **What's being asked for?** A subarray/substring → sliding window. Pairs/triplets → two
   pointers. All combinations → backtracking. An optimal choice among overlapping
   subproblems → dynamic programming. Top/bottom k → a heap.
3. **Any special constraints?** Values confined to a known range → cyclic sort. Need a
   running median → two heaps. Must modify in place → two pointers or cyclic sort.
4. **What time complexity is realistic given the input size?** If n can be ~10^7+, you
   likely need O(n) or O(n log n) — that alone rules out most backtracking/brute-force
   approaches and points toward one of the linear-time patterns above.

Patterns compose — a hard problem is often two of these stacked (e.g. binary search over an
answer combined with a greedy or DFS check at each candidate).

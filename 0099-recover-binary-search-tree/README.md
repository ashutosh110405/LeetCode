# [99. Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/submissions/2220666455/)

![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-orange?style=flat-square)
![Language: python3](https://img.shields.io/badge/Language-python3-blue?style=flat-square)
![Runtime](https://img.shields.io/badge/Runtime-N%2FA-success?style=flat-square)
![Memory](https://img.shields.io/badge/Memory-N%2FA-informational?style=flat-square)


### Topics
`Tree` `Depth-First Search` `Binary Search Tree` `Binary Tree`

---

### Description

You are given the `root` of a binary search tree (BST), where the values of **exactly** two nodes of the tree were swapped by mistake. *Recover the tree without changing its structure*.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2020/10/28/recover1.jpg)

```
**Input:** root = [1,3,null,null,2]
**Output:** [3,1,null,null,2]
**Explanation:** 3 cannot be a left child of 1 because 3 > 1. Swapping 1 and 3 makes the BST valid.
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2020/10/28/recover2.jpg)

```
**Input:** root = [3,1,4,null,null,2]
**Output:** [2,1,4,null,null,3]
**Explanation:** 2 cannot be in the right subtree of 3 because 2 < 3. Swapping 2 and 3 makes the BST valid.
```

**Constraints:**

- The number of nodes in the tree is in the range `[2, 1000]`.
	
- `-2^31 <= Node.val <= 2^31 - 1`

**Follow up:** A solution using `O(n)` space is pretty straight-forward. Could you devise a constant `O(1)` space solution?

---

*Solved on Dec 19, 2026 using **LeetCommit**.*

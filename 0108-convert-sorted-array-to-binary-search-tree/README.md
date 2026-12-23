# [108. Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/submissions/2223466416/)

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen?style=flat-square)
![Language: python3](https://img.shields.io/badge/Language-python3-blue?style=flat-square)
![Runtime](https://img.shields.io/badge/Runtime-N%2FA-success?style=flat-square)
![Memory](https://img.shields.io/badge/Memory-N%2FA-informational?style=flat-square)


### Topics
`Array` `Divide and Conquer` `Tree` `Binary Search Tree` `Binary Tree`

---

### Description

Given an integer array `nums` where the elements are sorted in **ascending order**, convert *it to a****height-balanced*** *binary search tree*.

**Example 1:**

![image](https://assets.leetcode.com/uploads/2021/02/18/btree1.jpg)

```
**Input:** nums = [-10,-3,0,5,9]
**Output:** [0,-3,9,-10,null,5]
**Explanation:** [0,-10,5,null,-3,null,9] is also accepted:

![image](https://assets.leetcode.com/uploads/2021/02/18/btree2.jpg)
```

**Example 2:**

![image](https://assets.leetcode.com/uploads/2021/02/18/btree.jpg)

```
**Input:** nums = [1,3]
**Output:** [3,1]
**Explanation:** [1,null,3] and [3,1] are both height-balanced BSTs.
```

**Constraints:**

- `1 <= nums.length <= 10^4`
	
- `-10^4 <= nums[i] <= 10^4`
	
- `nums` is sorted in a **strictly increasing** order.

---

*Solved on Dec 23, 2026 using **LeetCommit**.*

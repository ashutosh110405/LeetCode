# [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/submissions/2218647377/)

![Difficulty: Hard](https://img.shields.io/badge/Difficulty-Hard-red?style=flat-square)
![Language: python3](https://img.shields.io/badge/Language-python3-blue?style=flat-square)
![Runtime](https://img.shields.io/badge/Runtime-N%2FA-success?style=flat-square)
![Memory](https://img.shields.io/badge/Memory-N%2FA-informational?style=flat-square)


### Topics
`Hash Table` `String` `Sliding Window`

---

### Description

Given two strings `s` and `t` of lengths `m` and `n` respectively, return *the **minimum window*** ***substring****of*`s`*such that every character in*`t`*(**including duplicates**) is included in the window*. If there is no such substring, return *the empty string*`""`.

The testcases will be generated such that the answer is **unique**.

**Example 1:**

```
**Input:** s = "ADOBECODEBANC", t = "ABC"
**Output:** "BANC"
**Explanation:** The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
```

**Example 2:**

```
**Input:** s = "a", t = "a"
**Output:** "a"
**Explanation:** The entire string s is the minimum window.
```

**Example 3:**

```
**Input:** s = "a", t = "aa"
**Output:** ""
**Explanation:** Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
```

**Constraints:**

- `m == s.length`
	
- `n == t.length`
	
- `1 <= m, n <= 10^5`
	
- `s` and `t` consist of uppercase and lowercase English letters.

**Follow up:** Could you find an algorithm that runs in `O(m + n)` time?

---

*Solved on Dec 16, 2026 using **LeetCommit**.*

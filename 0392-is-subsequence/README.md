# [392. Is Subsequence](https://leetcode.com/problems/is-subsequence/submissions/2214899827/)

![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-brightgreen?style=flat-square)
![Language: python3](https://img.shields.io/badge/Language-python3-blue?style=flat-square)
![Runtime](https://img.shields.io/badge/Runtime-N%2FA-success?style=flat-square)
![Memory](https://img.shields.io/badge/Memory-N%2FA-informational?style=flat-square)


### Topics
`Two Pointers` `String` `Dynamic Programming`

---

### Description

Given two strings `s` and `t`, return `true`*if*`s`*is a **subsequence** of*`t`*, or*`false`*otherwise*.

A **subsequence** of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., `"ace"` is a subsequence of `"abcde"` while `"aec"` is not).

**Example 1:**

```
**Input:** s = "abc", t = "ahbgdc"
**Output:** true
```

**Example 2:**

```
**Input:** s = "axc", t = "ahbgdc"
**Output:** false
```

**Constraints:**

- `0 <= s.length <= 100`
	
- `0 <= t.length <= 10^4`
	
- `s` and `t` consist only of lowercase English letters.

**Follow up:** Suppose there are lots of incoming `s`, say `s_1, s_2, ..., s_k` where `k >= 10^9`, and you want to check one by one to see if `t` has its subsequence. In this scenario, how would you change your code?

---

*Solved on Dec 11, 2026 using **LeetCommit**.*

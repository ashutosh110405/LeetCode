from typing import List


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []

        def backtrack(start: int, remaining: int, path: List[int]) -> None:
            if remaining == 0:
                res.append(path.copy())
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                val = candidates[i]
                if val > remaining:
                    break

                path.append(val)
                backtrack(i + 1, remaining - val, path)
                path.pop()

        backtrack(0, target, [])
        return res
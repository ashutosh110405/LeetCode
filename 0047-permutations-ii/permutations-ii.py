from collections import Counter
from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        results = []
        counts = Counter(nums)
        path = []

        def backtrack() -> None:
            if len(path) == len(nums):
                results.append(path[:])
                return

            for num in counts:
                if counts[num] > 0:
                    path.append(num)
                    counts[num] -= 1
                    backtrack()
                    path.pop()
                    counts[num] += 1

        backtrack()
        return results
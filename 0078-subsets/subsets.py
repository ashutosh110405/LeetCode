from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = [[]]

        for num in nums:
            res.extend(curr + [num] for curr in res)

        return res
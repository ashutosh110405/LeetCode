from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        n = len(s)
        if n < 4 or n > 12:
            return []

        results: List[str] = []
        segments: List[str] = []

        def backtrack(start: int) -> None:
            if len(segments) == 4:
                if start == n:
                    results.append(".".join(segments))
                return

            for length in range(1, 4):
                if start + length > n:
                    break

                part = s[start : start + length]
                if (len(part) > 1 and part[0] == "0") or int(part) > 255:
                    continue

                segments.append(part)
                backtrack(start + length)
                segments.pop()

        backtrack(0)
        return results
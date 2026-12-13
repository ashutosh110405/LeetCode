from collections import defaultdict, deque
from typing import List


class Solution:
    def calcEquation(
        self,
        equations: List[List[str]],
        values: List[float],
        queries: List[List[str]],
    ) -> List[float]:
        graph: dict[str, list[tuple[str, float]]] = defaultdict(list)

        for (u, v), val in zip(equations, values):
            graph[u].append((v, val))
            graph[v].append((u, 1.0 / val))

        def bfs(src: str, dst: str) -> float:
            if src not in graph or dst not in graph:
                return -1.0
            if src == dst:
                return 1.0

            queue = deque([(src, 1.0)])
            visited = {src}

            while queue:
                node, prod = queue.popleft()
                if node == dst:
                    return prod

                for neighbor, weight in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, prod * weight))

            return -1.0

        return [bfs(src, dst) for src, dst in queries]
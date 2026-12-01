class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        g = [[] for _ in range(n)]
        for (u, v), p in zip(edges, succProb):
            g[u].append((v, p))
            g[v].append((u, p))
        prob = [0] * n
        prob[start_node] = 1
        q = [(-1, start_node)]
        while q:
            p, u = heapq.heappop(q)
            p = -p
            if u == end_node:
                return p
            for v, w in g[u]:
                if p * w > prob[v]:
                    prob[v] = p * w
                    heapq.heappush(q, (-prob[v], v))
        return 0

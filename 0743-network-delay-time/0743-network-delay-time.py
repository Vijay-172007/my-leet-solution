class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = {}

        for u, v, w in times:
            graph.setdefault(u, []).append((v, w))

        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        pq = [(0, k)]

        while pq:
            time, node = heapq.heappop(pq)

            if time > dist[node]:
                continue

            for v, w in graph.get(node, []):
                new_time = time + w

                if new_time < dist[v]:
                    dist[v] = new_time
                    heapq.heappush(pq, (new_time, v))

        ans = max(dist[1:])
        return ans if ans != float('inf') else -1
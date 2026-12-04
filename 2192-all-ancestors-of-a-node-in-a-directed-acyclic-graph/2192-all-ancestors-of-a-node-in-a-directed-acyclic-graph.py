class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        graph = [[] for _ in range(n)]
        indegree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1

        ancestors = [set() for _ in range(n)]

        queue = deque([i for i in range(n) if indegree[i] == 0])

        while queue:
            u = queue.popleft()
            for v in graph[u]:
                ancestors[v].add(u)
                ancestors[v].update(ancestors[u])
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)

        return [sorted(list(s)) for s in ancestors]
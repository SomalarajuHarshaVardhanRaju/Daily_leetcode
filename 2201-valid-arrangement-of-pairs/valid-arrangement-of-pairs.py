from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build the directed graph
        for start, end in pairs:
            graph[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1

        # Find the starting node
        start_node = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start_node = node
                break

        # Hierholzer's algorithm
        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        # Reverse the path
        path.reverse()

        # Convert nodes into pairs
        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
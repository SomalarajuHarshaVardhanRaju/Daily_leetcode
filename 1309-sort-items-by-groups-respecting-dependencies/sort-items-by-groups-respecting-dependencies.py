from collections import defaultdict, deque
class Solution:
    def sortItems(self, n: int, m: int, group: list[int],
                  beforeItems: list[list[int]]) -> list[int]:

        # Step 1: Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create graphs and indegree arrays
        group_graph = defaultdict(list)
        item_graph = defaultdict(list)

        group_indegree = [0] * m
        item_indegree = [0] * n

        # Step 3: Build dependency graphs
        for v in range(n):
            for u in beforeItems[v]:

                if group[u] == group[v]:
                    item_graph[u].append(v)
                    item_indegree[v] += 1

                else:
                    group_graph[group[u]].append(group[v])
                    group_indegree[group[v]] += 1

        # Step 4: Topological sorting function
        def topological_sort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            return result if len(result) == size else []

        # Step 5: Sort groups
        sorted_groups = topological_sort(
            group_graph, group_indegree, m
        )

        if not sorted_groups:
            return []

        # Step 6: Sort individual items
        sorted_items = topological_sort(
            item_graph, item_indegree, n
        )

        if not sorted_items:
            return []

        # Step 7: Group sorted items
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Step 8: Construct final answer
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer

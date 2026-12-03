from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        def topo_sort(num_nodes: int, adj: list[list[int]], indeg: list[int]) -> list[int]:
            q = deque(i for i in range(num_nodes) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == num_nodes else []

        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj = [[] for _ in range(next_group)]
        group_indeg = [0] * next_group
        seen_group_edges = set()

        for v in range(n):
            gv = group[v]
            for u in beforeItems[v]:
                item_adj[u].append(v)
                item_indeg[v] += 1
                gu = group[u]
                if gu != gv and (gu, gv) not in seen_group_edges:
                    seen_group_edges.add((gu, gv))
                    group_adj[gu].append(gv)
                    group_indeg[gv] += 1

        group_order = topo_sort(next_group, group_adj, group_indeg)
        if not group_order:
            return []

        item_order = topo_sort(n, item_adj, item_indeg)
        if not item_order:
            return []

        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        ans = []
        for g in group_order:
            ans.extend(grouped_items[g])
        return ans
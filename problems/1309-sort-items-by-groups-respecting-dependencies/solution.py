class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        def topological_sort(
            nodes: List[int],
            adj: Dict[int, List[int]],
            indegree: Dict[int, int],
        ) -> List[int]:
            queue = deque(node for node in nodes if indegree[node] == 0)
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in adj[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == len(nodes) else []

        group_id = m
        group_items = defaultdict(list)
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
            group_items[group[i]].append(i)

        group_adj = defaultdict(list)
        group_indegree = defaultdict(int)
        item_adj = defaultdict(list)
        item_indegree = defaultdict(int)

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                prev_group = group[prev]
                if prev_group == curr_group:
                    item_adj[prev].append(curr)
                    item_indegree[curr] += 1
                else:
                    group_adj[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        group_order = topological_sort(
            list(range(group_id)), group_adj, group_indegree
        )
        if not group_order:
            return []

        res = []
        for g in group_order:
            items = group_items[g]
            if not items:
                continue
            item_order = topological_sort(items, item_adj, item_indegree)
            if not item_order:
                return []
            res.extend(item_order)

        return res

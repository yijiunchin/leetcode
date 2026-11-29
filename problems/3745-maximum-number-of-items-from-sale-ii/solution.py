class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        cnt = Counter(f for f, _ in items)
        max_f = max(cnt)
        free_cap = {
            f: sum(cnt[m] for m in range(f, max_f + 1, f)) - 1 for f in cnt
        }

        min_p = min(p for _, p in items)
        ans = 0
        for f, p in sorted(items, key=lambda x: x[1]):
            if p >= 2 * min_p or budget < p:
                break
            take = min(free_cap[f], budget // p)
            ans += take * 2
            budget -= take * p

        return ans + budget // min_p

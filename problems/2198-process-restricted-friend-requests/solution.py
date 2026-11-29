class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                ans.append(True)
            elif any(
                (find(x), find(y)) in ((ru, rv), (rv, ru))
                for x, y in restrictions
            ):
                ans.append(False)
            else:
                parent[ru] = rv
                ans.append(True)
        return ans

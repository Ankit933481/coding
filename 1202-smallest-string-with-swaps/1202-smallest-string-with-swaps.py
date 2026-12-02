class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        groups: dict[int, list[str]] = {}
        for i, ch in enumerate(s):
            groups.setdefault(find(i), []).append(ch)

        for chars in groups.values():
            chars.sort(reverse=True)

        return "".join(groups[find(i)].pop() for i in range(n))
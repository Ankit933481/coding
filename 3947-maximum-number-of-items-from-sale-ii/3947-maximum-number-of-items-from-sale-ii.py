class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        gain = [0] * (n + 1)

        for f, p in items:
            freq[f] += 1

        for f in range(1, n + 1):
            if freq[f]:
                for j in range(f, n + 1, f):
                    gain[f] += freq[j]
                gain[f] -= 1

        items.sort(key=lambda x: x[1])
        cheap = items[0][1]
        ans = 0

        for f, p in items:
            if p >= 2 * cheap:
                break

            k = min(gain[f], budget // p)
            ans += 2 * k
            budget -= k * p

        return ans + budget // cheap
class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        res = [0] * n
        if k == 0:
            return res

        l, r = (1, k) if k > 0 else (n + k, n - 1)
        total = 0
        for i in range(l, r + 1):
            total += code[i]

        for i in range(n):
            res[i] = total
            total -= code[l % n]
            l += 1
            r += 1
            total += code[r % n]
        return res

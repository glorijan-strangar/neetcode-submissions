class Solution:
    def arrangeCoins(self, n: int) -> int:
        if n == 1:
            return 1
        step = 1
        count = n
        res = 0
        while True:
            count -= step
            if count <= 0:
                return res
            res += 1
            step += 1
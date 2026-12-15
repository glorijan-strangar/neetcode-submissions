class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 0
        if n == 0:
            return 1

        res = 1
        pow = abs(n)

        while pow:
            if pow % 2 != 0:
                res *= x
            x = x*x
            pow //= 2
        if n >= 0:
            return res
        return 1/res
        
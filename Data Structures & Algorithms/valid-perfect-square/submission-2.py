class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num == 1:
            return True
        for i in range(2, num//2):
            if i * i == num:
                return True
            elif i * i > num:
                return False
        return False
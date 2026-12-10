class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            right = len(arr)-1
            max = 0
            while i < right:
                if arr[right] > max:
                    max = arr[right]
                right -= 1
            arr[i] = max
        arr[-1] = -1
        return arr
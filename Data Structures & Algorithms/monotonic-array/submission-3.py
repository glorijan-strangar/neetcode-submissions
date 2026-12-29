class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        i = 0
        while nums[i] == nums[i+1]:
            if i+1 == len(nums)-1:
                return True
            i += 1
            continue
        if nums[i] < nums[i+1]:
            return self.shrinking(nums)
        return self.growing(nums)

    def growing(self, nums):
        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                return False
        return True
    
    def shrinking(self, nums):
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                return False
        return True

        
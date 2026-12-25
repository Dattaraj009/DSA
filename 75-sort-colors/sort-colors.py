class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l0 = 0
        l1 = 0
        l2 = 0
        n = len(nums)
        r = 0
        for i in range(0,n):
            if nums[i] == 0:
                l0 += 1
            elif nums[i] == 1:
                l1 += 1
            elif nums[i] == 2:
                l2 += 1
        
        while r<l0:
            nums[r] = 0
            r += 1
        while r<l1+l0:
            nums[r] = 1
            r += 1
        while  r<l2+l1+l0:
            nums[r] = 2
            r += 1

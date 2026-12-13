class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        r = 0
        l = 0
        maxi = 0
        while r<n:
           if nums[r] != 1:
               l = r + 1
           store = (r-l)+1
           if store > maxi:
                maxi = store

           r += 1
        
        return maxi
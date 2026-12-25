class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k == 0 or k == 1:
            return 0
        l = 0
        r = 0
        n = len(nums)
        mul = 1
        cnt = 0
        while r<n:
            mul *= nums[r]
            while mul >= k and l <= r:
                mul = mul / nums[l]
                l += 1
            
            if r >= l: cnt += (r-l+1)
            r += 1
            
        return cnt


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        l = 0
        r = 0
        mpp = {}
        maxi = 0

        while r < n:
            if s[r] in mpp:
                while s[r] in mpp:
                    mpp.pop(s[l])
                    l += 1

            mpp[s[r]] = 1

            maxi = max(maxi, r - l + 1)
            r += 1

        return maxi
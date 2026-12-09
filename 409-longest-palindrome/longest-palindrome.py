class Solution:
    def longestPalindrome(self, s: str) -> int:
        map = {}
        cnt = 0
        n = len(s)
        for i in range(0,n):
            if s[i] not in map:
                map[s[i]] = 1
            else:
                map[s[i]] += 1
        
        for i in map:
            if map[i] >= 2:
               while map[i] >= 2:
                map[i] -= 2
                cnt += 2
            
        if cnt < n:
            cnt += 1
        
        return cnt
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        max_len, start = 0, 0
        
        for i in range(n):
            l, r = i, i
            while(l>=0 and r<n and s[l]==s[r]):
                if r-l+1 > max_len:
                    max_len = r-l+1
                    start = l
                l-=1
                r+=1

            l, r = i, i+1
            while(l>=0 and r<n and s[l]==s[r]):
                if r-l+1 > max_len:
                    max_len = r-l+1
                    start = l
                
                l-=1
                r+=1

        return s[start:start+max_len]
               

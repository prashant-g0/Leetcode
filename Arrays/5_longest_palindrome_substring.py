# approach
"""
expand around the center for odd and even lengths of subsring

Time Complexity: O(n^2)
Space Complexity:O(1) excluding the space for answer
"""
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n=len(s)
        ans=""

        for i in range(n):
            l,r=i,i
            while l>=0 and r<n and s[l]==s[r]:
                if r-l+1 > len(ans):
                    ans=s[l:r+1]
                l-=1
                r+=1

            l,r=i,i+1
            while l>=0 and r<n and s[l]==s[r]:
                if r-l+1 > len(ans):
                    ans=s[l:r+1]
                l-=1
                r+=1
        
        return ans

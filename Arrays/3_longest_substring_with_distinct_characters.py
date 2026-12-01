# approach
"""
sliding window approach where we;
  expand the right pointer until distinct char is found and 
  shrink the left pointer when repeated element is found

Time Complexity: O(n)
Space Complexity: O(n)
"""
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, res = 0, 0
        seen = dict()

        for r in range(len(s)):
            if s[r] in seen:
                l = max(l, seen[s[r]]+1)
            
            seen[s[r]] = r
            res = max(res, r-l+1)
        
        return res

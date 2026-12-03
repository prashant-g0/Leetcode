#approach
"""
Sliding window + hashmap
for each char in string add chars in map
if map length is greater than k;
  remove chars at l and move l forward
if map length equal to k;
  calculate length

Time Complexity: O(n)
Space Complexity: O(k)
"""

class Solution:
    def longestKSubstr(self, s, k):
        from collections import defaultdict

        n=len(s)
        l,r=0,0
        seen=defaultdict(int)
        length=-1

        while r<n:
            seen[s[r]]+=1

            while len(seen)>k:
                seen[s[l]]-=1
                if seen[s[l]]==0:
                    del seen[s[l]]
                l+=1
            
            if len(seen)==k:
                length=max(length, r-l+1)

            r+=1

        return length

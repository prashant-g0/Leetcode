# approach
"""
Sliding winding + Array freq map

create 2 array freq map ( array freq map is better when char set is limited & fixed)
generate freq map for s1
start generating freq map for s2
  shrink the window when window is bigger than length of s1
  if window is equal to length of s1;
    check the freq maps, if map is equal return true

Time Complexity: O(n)
Space Complexity: 2(n)
"""

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1,n2=len(s1),len(s2)
        if n2<n1: return False

        freq1 = [0]*(26+1)
        for i in range(n1):
            freq1[ord(s1[i])-96]+=1

        freq2 = [0]*(26+1)
        l,r=0,0

        while r<n2:
            freq2[ord(s2[r])-96]+=1
            if r-l+1>n1:
                freq2[ord(s2[l])-96]-=1
                l+=1
            if r-l+1==n1:
                isMatch=True
                for i in range(1,27):
                    if freq1[i]!=freq2[i]:
                        isMatch=False
                        break
                if isMatch:
                    return True 
            
            r+=1

        return False
        

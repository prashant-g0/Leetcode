# approach
"""
format the string by removing all non alpha-numeric chars 
compare the formatted one with the reverse of it

Time Complexity: O(n)
Space Complexity: O(n)

Space can be optimized using two pointers (below)
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        def format(s: str) -> str:
            n=len(s)
            l=[]
            for v in s:
                if v.isalnum():
                    l.append(v.lower())
            return ''.join(l)
        f=format(s)
        return f==f[::-1]

# approach
"""
initialize two pointers on the extreme ends
until they don't cross each other;
    skip all the non alpha-num chars
    compare the chars at l and r
    if they match it's a probable palindrome
    if they don't match it's not a palindrome
    return result 

Time Complexity: O(n)
Space Complexity: O(1)
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=len(s)
        l,r=0,n-1

        while l<=r:
            while l<=r and not s[l].isalnum():
                l+=1
            while r>=l and not s[r].isalnum():
                r-=1
            
            if l<=r:
                if s[l].lower()==s[r].lower():
                    l+=1
                    r-=1
                else:
                    return False

        return True
    

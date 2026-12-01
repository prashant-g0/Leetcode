# approach
"""
format the string by removing all non alpha-numeric chars 
compare the formatted one with the reverse of it

Time Complexity: O(n)
Space Complexity: O(n)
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

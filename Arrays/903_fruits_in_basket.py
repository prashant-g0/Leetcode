# approach
"""
maintain freq of two fruits
if third fruit appears remove the previous fruits from the freq until only two is left
maintain maximum of fruits everytime

Time complexity: O(n)
Space complexity: O(k) where k is the number of fruits in basket
"""
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        n=len(fruits)
        basket=0
        from collections import defaultdict
        freq=defaultdict(int)

        l,r=0,0

        while r<n:
            freq[fruits[r]]+=1

            while len(freq)>2:
                freq[fruits[l]]-=1
                if freq[fruits[l]]==0:
                    del freq[fruits[l]]
                l+=1
            
            basket=max(basket, r-l+1)
            r+=1
        
        return basket

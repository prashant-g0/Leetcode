# approach
"""
maintain current sum for each position
if current sum exceeds target; reduce the current sum
if current sum equalss target; maintain length 

Time complexity: O(n)
Space Complexity: O(1)
"""
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        ans=float('inf')
        n=len(nums)

        l,r=0,0
        currSum=0

        while r<n:
            currSum+=nums[r]

            while currSum>=target:
                ans=min(ans, r-l+1)
                currSum-=nums[l]
                l+=1

            r+=1
        
        return 0 if ans==float('inf') else ans

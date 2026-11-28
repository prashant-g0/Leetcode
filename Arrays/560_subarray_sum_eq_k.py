# approach 
"""
keep a track of sum of all the previous elements till now
if that is equal to k: increase count
now current sum is equal to k, subtract k from current sum and you will get nullify sum
we can for more subarray equal to k by the times of nullify sum we have seen
if nullify sum in mapp; increase the count by the number of times nullify sum have appeared
include current sum in mapp for future references of nullify sum 

Time complexity: O(n)
Space Complexity: O(n)
"""
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        from collections import defaultdict
        n=len(nums)
        mapp=defaultdict(int)
        summ=0
        count=0
        for i in range(n):
            summ+=nums[i]
            if summ==k: 
                count+=1

            target=summ-k
            if target in mapp:
                count+=mapp[target]

            mapp[summ]+=1
        
        return count

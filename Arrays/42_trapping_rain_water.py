# approach
"""
calculate left maximum for each point
calculate right maximum for each point

now we can hold water till the minimum height of its left and right maximums
calculate the minimum of maximum heights
reduce the self height as it cannot be filled with water
ans is the capacity of water that can be trapper

Time complexity of O(n)
Space complexity of O(n)

To optimize this further, we can use 4 pointers (below the code)
"""
class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        prefix=[height[0]]
        suffix=[0]*n
        suffix[n-1]=height[n-1]

        for i in range(1,n):
            prefix.append(max(height[i], prefix[i-1]))

        for i in range(n-2,-1,-1):
            suffix[i] = max(height[i], suffix[i+1])
        
        capacity = 0
        for i in range(n):
            capacity+=max(min(prefix[i],suffix[i])-height[i],0)
        
        return capacity

# approach 
"""
here we calculate the capacity on the go

the water holding capacity is limited by the minimum height of the block
if l-side is smaller water can be stored ther otherwise on the r-side
if current block is greater than maximum of till now either for l or r; water cannot be stored here
remeber this block as maximum now
if current block is smallter than maximum of till now; water can be stored here
update water holding capacity

Time complexity: O(n)
Space Complexity: o(1)
"""
class Solution:
    def maxWater(self, height):
        # code here
        n=len(height)
        l,r=0,n-1
        lmax,rmax=0,0
        capacity=0
        
        while l<r:
            if height[l]<height[r]:
                if height[l]>lmax:
                    lmax=height[l]
                else:
                    capacity+=lmax-height[l]
                l+=1
            else:
                if height[r]>rmax:
                    rmax=height[r]
                else:
                    capacity+=rmax-height[r]
                r-=1
        
        return capacity

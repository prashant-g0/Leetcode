# approach 
# use two pointers
# calculate lenght with minimum height & width with the distance b/w them
# calculate area using lenght*breadth
# save maximum area
# move pointer with minimum height
# time complexity: O(n)
# space complexity: O(1)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        l,r=0,n-1
        ans=float('-inf')

        while l<r:
            length=min(height[l], height[r])
            width=r-l
            area=length*width

            ans=max(ans,area)

            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        
        return ans

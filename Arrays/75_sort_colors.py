# approach 
# simple: count the frequency of the elements and overwrite the original array
# drawbacks: unnecessary space complexity to store frequency

# use three flags, low,mid,high
# we want all the 0's before mid and all the 2's after mid
# check mid
# if mid is 0; swap with low and update low & mid by 1
# if mid is 2; swap with high and move high by -1
# else move mid by 1, because 1 is at its correct position

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        low,mid,high=0,0,n-1

        while mid<=high:
            if nums[mid]==0:
                nums[mid],nums[low]=nums[low],nums[mid]
                low+=1
                mid+=1
            elif nums[mid]==2:
                nums[mid],nums[high]=nums[high],nums[mid]
                high-=1
            else:
                mid+=1

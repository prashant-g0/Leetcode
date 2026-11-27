# approach:
# sort the array so similar numbers come together 
# fix one number nums[i]
# traverse with other two variables
# check for the target and sum and update variables accordingly
# time complexity: O(n^2); sorting-O(n log n) + outer loop O(n) + two pointer traversal O(n)
# space complexity: O(n^2); sorting takes O(n) and rest depends on the number of triplets

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        ans = []

        for i in range(n-2):
            if i>0 and nums[i] == nums[i-1]:
                continue
            
            j,k=i+1,n-1

            while j<k:
                sum = nums[i]+nums[j]+nums[k]
                if sum > 0:
                    k -= 1
                elif sum < 0:
                    j+=1
                else:
                    ans.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1

                    while j<k and nums[j]==nums[j-1]:
                        j+=1
                    
                    while j<k and nums[k]==nums[k+1]:
                        k-=1
        return ans

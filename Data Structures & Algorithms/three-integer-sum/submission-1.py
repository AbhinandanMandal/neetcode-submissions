class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # One of the easiest approach is, 3 loops and O(n^3) solution, but that leads to a failure of time complexity. 
        # The better approach would be
        # Learnt from Neetcode.io
        res=[]
        nums.sort() # first we'll sort the array

        for i, a in enumerate(nums):
            if i>0 and a==nums[i-1]:
                continue # we don't take the dublicates
        
        # then we'll follow the two pointer style solution
            l,r = i+1, len(nums)-1
            while l<r:
                threeSum = a + nums[l] + nums[r]
                if threeSum>0:
                    r-=1
                elif threeSum<0:
                    l+=1
                else:
                    res.append([a, nums[l], nums[r]])
                    # for changing the pointer we then only need to update the left pointer along the array
                    l+=1
                    while nums[l] == nums[l-1] and l<r:
                        l+=1
        return res
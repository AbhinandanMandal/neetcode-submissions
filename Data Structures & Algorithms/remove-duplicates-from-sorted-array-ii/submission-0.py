class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # So, the solution is, 
        # a number must of 2 times and not more than that
        # the solution has to be in-place (so no extra container)
        k  = 0
        for num in nums:
            if k<2 or num!=nums[k-2]: # atmost 2 allowed
                nums[k]=  num
                k+=1
        return k

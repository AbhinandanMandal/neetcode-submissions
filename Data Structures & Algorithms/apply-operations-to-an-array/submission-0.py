class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        new_nums=nums[:]
        for i in range(len(nums)-1):
            # we'll check the adjacent pairs simultaniously
            if new_nums[i]==new_nums[i+1]:
                new_nums[i]*=2
                new_nums[i+1]=0
            # else, it stays the same

        # sorting the new_nums into zeros and non-zeros
        non_zeros = [x for x in new_nums if x!=0]
        zeros = [x for x in new_nums if x == 0]
        return non_zeros + zeros

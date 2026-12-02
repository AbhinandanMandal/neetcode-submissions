class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        parity = [0]*len(nums)
        i = 0
        j = len(nums) - 1
        if len(nums) == 1:
            return nums
        else:
            for num in nums:
                if num%2 == 0:
                    parity[i] = num
                    i+=1
                else:
                    parity[j] = num
                    j-=1
        return parity

        
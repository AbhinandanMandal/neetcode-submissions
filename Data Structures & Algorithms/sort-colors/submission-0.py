class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # So, the way, in which we can do this problem is by
        # taking the minimum and swapping with the large
        # this is a two pointer follow approach between mid and high
        low = mid = 0
        high = len(nums)-1
        
        while mid<=high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                # when the immediate first is 0 itself then there is no point of shuffling
                mid+=1
                low+=1
            elif nums[mid]==1:
                mid+=1 # if second element is 1 (which we want, then also no meanig of shuffling)
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high-=1
                # In other than that, we need to do the shuffling
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # nums1, nums2 = nums[k:], nums[:k]
        # We'll follow this approach but with a little twist into it
        n = len(nums)
        if n == 0:
            return
        k %= n
        nums[:] = nums[-k:] + nums[:-k] if k else nums
        
    
        
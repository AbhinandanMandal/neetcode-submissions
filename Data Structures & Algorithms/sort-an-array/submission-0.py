class Solution:
    def mergeSubarray(self, nums:List[int], low:int, mid:int, high:int) -> List[int]:
        nums1 = nums[low:mid]
        nums2 = nums[mid: high]
        m,n = len(nums1), len(nums2)
        i,j = 0,0
        k = low

        while (i<m and j<n):
            if nums1[i]<=nums2[j]:
                nums[k] = nums1[i]
                i+=1
            else:
                nums[k] = nums2[j]
                j+=1
            k+=1

        while (i<m):
            nums[k] = nums1[i]
            k+=1
            i+=1

        while (j<n):
            nums[k] = nums2[j]
            k+=1
            j+=1
    
    def _sort_range(self, nums:List[int], low:int, high:int) -> None:
        if high-low <= 1:
            return 

        mid = (low + high)//2
        self._sort_range(nums, low, mid)
        self._sort_range(nums, mid, high)
        self.mergeSubarray(nums, low, mid, high)
            
    def sortArray(self, nums: List[int]) -> List[int]:
        self._sort_range(nums, 0, len(nums))
        return nums
        
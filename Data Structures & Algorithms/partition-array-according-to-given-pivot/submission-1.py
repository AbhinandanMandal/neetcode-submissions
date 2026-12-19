class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        # How can i solve the problem, let say, nums[i]<pivot then [at first, then equals, then large]
        less=[]
        equal=[]
        large=[]
        
        for num in nums:
            if num<pivot:
                less.append(num)
            if num == pivot:
                equal.append(num)
            if num>pivot:
                large.append(num)
                
        return less + equal + large

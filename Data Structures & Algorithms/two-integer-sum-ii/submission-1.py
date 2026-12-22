class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        Basically, at first, we can solve this at O(n^2) approach
        """

        # for i in range(len(numbers)):
        #     for j in range(len(numbers)):
        #         if i<j and numbers[i]+numbers[j] == target:
        #             return [i+1, j+1]
        # return -1

        # A more efficient approach would be
        i,j = 0, len(numbers)-1
        while i<j:
            current_sum = numbers[i] + numbers[j]
            if current_sum == target:
                return [i+1, j+1]
            elif current_sum< target:
                i+=1
            else:
                j-=1
        return []
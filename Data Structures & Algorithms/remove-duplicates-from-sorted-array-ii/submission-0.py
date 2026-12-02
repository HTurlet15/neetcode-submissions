class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0
        last_n = nums[0]-1
        count = 0
        for n in nums :
            if last_n != n :
                last_n = n
                count = 0
            if count < 2 :
                nums[k] = n
                k += 1
                count += 1
                last_n = n     
        return k

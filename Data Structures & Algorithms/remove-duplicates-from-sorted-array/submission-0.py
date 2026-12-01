class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()
        k = 0
        for n in nums :
            if n not in seen:
                seen.add(n)
                nums[k] = n
                k += 1         
        return k
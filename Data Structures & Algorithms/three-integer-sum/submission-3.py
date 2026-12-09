class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        i = 0
        t = []

        while i < len(nums)-1 :
            if i > 0 and nums[i-1] == nums[i]:
                i += 1
            else :
                left = i+1
                right = len(nums)-1
                while left < right :
                    total = nums[i] + nums[right] + nums[left]
                    if total == 0 :
                        t.append([nums[i], nums[left], nums[right]])
                        right -= 1
                        while right > left and nums[right] == nums[right+1]:
                            right -=1
                        left += 1
                        while left < right and nums[left] == nums[left-1]:
                            left +=1
                    elif total > 0 :
                        right -= 1
                        while right > left and nums[right] == nums[right+1]:
                            right -=1
                    elif total < 0 :
                        left += 1
                        while left < right and nums[left] == nums[left-1]:
                            left +=1
                i+=1
        return t
                                
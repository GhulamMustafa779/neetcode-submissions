class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        size = len(nums)
        res = []
        nums.sort()

        for i in range(size):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i -1]:
                continue
            l = i + 1
            r = size - 1
            while l < r:
                value = nums[i] + nums[l] + nums[r]
                if value == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif value > 0:
                    r -= 1
                else:
                    l += 1

        return res 



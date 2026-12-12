class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        lis =[]
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break

            if i > 0 and a == nums[i - 1]:
                continue

            j, k = i + 1, len(nums) - 1
            while j < k:
                sum = a + nums[j] + nums[k]
                
                if sum > 0:
                    k -= 1
                elif sum < 0:
                    j += 1
                else:
                    lis.append((a, nums[j], nums[k]))
                    k -= 1
                    j += 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
        return lis
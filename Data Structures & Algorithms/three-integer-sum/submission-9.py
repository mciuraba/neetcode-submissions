class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n-2):
            if i==0 and nums[i] > 0:
                return []

            if i > 0 and nums[i-1]==nums[i]:
                continue
            
            j, k = i+1, n-1

            while j<k:
                s = nums[j] + nums[k] + nums[i]
                if s < 0:
                    j+=1
                elif s > 0:
                    k-=1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j+=1
                    while j < k and nums[j-1] == nums[j]:
                        j+=1

        return res

            
            
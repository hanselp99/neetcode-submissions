from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        x = defaultdict()
        
        for i, val in enumerate(nums):
            
            if x.get(val) is None:

                x[target - val] = i

            else:

                return [x[val], i]



            


        
        
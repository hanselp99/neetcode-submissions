class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        check = dict()
        for i in nums:
            check[i] = 0

        if len(nums) == len(check.keys()):
            return False
        return True
        

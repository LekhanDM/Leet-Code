class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        total = 0
        def backtrack(index,current_xor):
            nonlocal total 
            if index == len(nums):
                total += current_xor
                return
            backtrack(index+1, current_xor^nums[index])
            backtrack(index+1,current_xor)
        backtrack(0,0)
        return total
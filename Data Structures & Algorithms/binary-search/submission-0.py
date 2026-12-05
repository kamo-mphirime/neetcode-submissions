class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for digit in nums:
            if digit==target:
                return nums.index(digit)
        return -1
        
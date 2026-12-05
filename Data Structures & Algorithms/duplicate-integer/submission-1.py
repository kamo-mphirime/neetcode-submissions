class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self.nums=nums
        duplicate_counter={}
        for number in nums:
            if number not in duplicate_counter:
                duplicate_counter[number]=1
            else:
                duplicate_counter[number]+=1
        for key in duplicate_counter:
            if duplicate_counter[key]>1:
                return True
        return False

        
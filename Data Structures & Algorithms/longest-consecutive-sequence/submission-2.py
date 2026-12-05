class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        new_nums = sorted(nums)
        if len(nums)>0:
            longest=1
            long=1
        else:
            return 0

        for i, num in enumerate(new_nums):
            if i ==0:
                last=num
            elif num-last==1:
                long+=1
                if long >longest:
                    longest=long
            elif num-last!=0:
                if long >longest:
                    longest=long
                long=1
                
            last=num
        if long >longest:
                    longest=long
        return longest
        
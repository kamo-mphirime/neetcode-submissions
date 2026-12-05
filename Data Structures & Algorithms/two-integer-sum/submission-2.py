class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result=[]
        found=False
        
        for i in range(len(nums)):
            if found:
                break
            for j in range(len(nums)):
                if nums[i] +nums[j]==target:
                    if i!=j:
                        result.append(min(i,j))
                        result.append(max(i,j))
                        found =True
        return result

        
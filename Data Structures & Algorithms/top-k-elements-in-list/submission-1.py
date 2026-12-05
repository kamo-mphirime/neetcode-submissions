class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency={}
        values=[]
        result=[]

        for number in nums:
            if number in frequency:
                frequency[number]+=1
            else:
                frequency[number]=1

        for key in frequency:
            values.append(key)
        print("valeus are here my guy", values)

        for _ in range(k):
            first=True
            for key in values:
                if first:
                    max_key=key
                    first=False
                    #print(max_key,"ran first ")
                elif frequency[key]>frequency[max_key]:
                        max_key=key
                    #    print("current max key ---->",values[values.index(max_key)])
            result.append(values.pop(values.index(max_key)))
            
        return result
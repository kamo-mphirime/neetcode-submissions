class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result=[[]]
        Nsignatures={}
        for word in strs:
            new_signature=sorted(word)
            if tuple(new_signature) not in (Nsignatures):

                Nsignatures[tuple(new_signature)]=[word]
            else:
                Nsignatures[tuple(new_signature)].append(word)

        return list(Nsignatures.values())
            


           
    
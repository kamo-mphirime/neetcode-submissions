class Solution:

    def encode(self, strs: List[str]) -> str:
            string2use=''
            for string in strs:
                string2use+=(str(len(string))+'#'+string)
            #print(string2use)
            return string2use


    def decode(self, s: str,) -> List[str]:
        initial_string=s[:]

        list=[]
        while len(initial_string)!=0:

            start=len(initial_string[:initial_string.index('#')])+1
            word_len=int(initial_string[:initial_string.index('#')])
            #print('word lenght',word_len)

            end_at=initial_string.index('#')+word_len+1
            #print('end at', end_at)
            list.append(initial_string[start:end_at])
            #print(list)

            #create new string to use next
            initial_string=initial_string[end_at:]
        
        return list

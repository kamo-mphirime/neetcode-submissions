class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        self.s=s
        self.t=t
        letters_s={}
        letters_t={}
        for letter in s:
            if letter not in letters_s:
                letters_s[letter]=1
            else:
                letters_s[letter]+=1
        for letter in t:
            if letter not in letters_t:
                letters_t[letter]=1
            else:
                letters_t[letter]+=1
                
        if len(s)!=len(t):
            return False        
        for key in letters_s:
            if key in letters_t :
                if letters_s[key]==letters_t[key]:
                    do='nothing'
                else:
                    return False
            else:
                return False
        return True
        
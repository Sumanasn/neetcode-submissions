class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        str1,str2=defaultdict(int), defaultdict(int)
        
        for i in range(len(s)):
            str1[s[i]] += 1
            str2[t[i]] += 1
        return str1==str2
            




        
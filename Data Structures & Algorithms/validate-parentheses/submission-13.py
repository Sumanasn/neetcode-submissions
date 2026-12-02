class Solution:
    def isValid(self, s: str) -> bool:
        pair={"(":")","{":"}","[":"]"}
        stck=[]
        for i in range(len(s)):
            if s[i] not in (")","}","]"):
                stck.append(s[i])
            elif len(stck)!=0:
                if pair[stck.pop()]!=s[i]:
                    return False
            else:
                return False
        
        return len(stck)==0




        
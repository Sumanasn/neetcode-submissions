class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_p=0
        additions=0

        for p in s:
            if p=='(' or p=='{' or p=='[':
                open_p+=1
            else:
                if open_p>0:
                    open_p-=1
                else:
                    additions+=1
        return open_p+additions

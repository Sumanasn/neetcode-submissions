class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1 or numRows>=len(s):
            return s
        res=[""]*numRows
        cur_row=0
        step=1

        for char in s:
            res[cur_row]+=char
            if cur_row==0:
                step=1
            elif cur_row==numRows-1:
                step=-1
            cur_row+=step
        return "".join(res)
        
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate=list(senate)
        D,R=deque(),deque()

        for i,c in enumerate(senate):
            if c=="R":
                R.append(i)
            else:
                D.append(i)
        
        while R and D:
            rturn=R.popleft()
            dturn=D.popleft()

            if rturn<dturn:
                R.append(rturn+len(senate))
            else:
                D.append(dturn+len(senate))
        return "Radiant" if R else "Dire" 
        
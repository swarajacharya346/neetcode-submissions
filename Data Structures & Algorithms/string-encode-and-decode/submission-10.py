class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        l=0
        for i in strs:
            s+=str(i)
            if(l<len(strs)-1):
                s+="%$%"
            l+=1
    
        return s
    def decode(self, s: str) -> List[str]:
        if s.split("%$%")==[]:
            return []
        if s.split("%$%")==[""]:
            return [""]
        return list(s.split("%$%"))
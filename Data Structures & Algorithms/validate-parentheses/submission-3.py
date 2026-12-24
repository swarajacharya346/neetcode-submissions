class Solution:
    def isValid(self, s: str) -> bool:
        flag=False
        i=0
        n=len(s)
        st=[]
        for ch in s:
            if(ch=="(" or ch=="[" or ch=="{"):
                st.append(ch)
            if len(st)!=0:
                if(ch==")" and st[-1]=="("):
                    st.pop(-1)
                else:
                    return False
                if(ch=="]" and st[-1]=="["):
                    st.pop(-1)
                else:
                    return False
                if(ch=="}" and st[-1]=="{"):
                    st.pop(-1)
                else:
                    return False
            else:
                return False
        if len(st)==0:
            flag=True
        return flag
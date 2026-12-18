class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            l = len(s)
            digit = str(l)
            encoded_str+=digit
            encoded_str+="+"
            encoded_str+=s
        return encoded_str

    def decode(self, s: str) -> List[str]:
        i = 0
        n = len(s)
        decoded = []
        while(i<n):
            curr = ""
            digit = ""
            while(s[i]!="+"):
                digit+=s[i]
                i+=1
            digit_int = int(digit)
            i+=1
            while(digit_int!=0):
                curr+=s[i]
                i+=1
                digit_int-=1
            decoded.append(curr)
        
        return decoded



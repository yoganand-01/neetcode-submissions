class Solution:

    def encode(self, strs: List[str]) -> str:
       encodedString = []
       for s in strs:
        subString = f"{len(s)}#{s}"
        encodedString.append(subString);
       return "".join(encodedString) 


    def decode(self, s: str) -> List[str]:
        decodedString = []
        i =0
        while i < len(s):
            j = s.find("#", i)
            stringLength = int(s[i:j])
            subString = s[j+1: stringLength+j+1]
            decodedString.append(subString)
            i = stringLength+j+1
        return decodedString

class Solution:

    def encode(self, strs: List[str]) -> str:
        # create a list to append every str in the list, then turn it into a string
        encoded = []
        for str in strs:
            encoded.append(f"{len(str)}#{str}")
        return "".join(encoded)
    
        
        


    def decode(self, s: str) -> List[str]:
       """
       use two pointers to find the # and the length, then slice the string,
       append it into a list.
       """
       decoded = []
       i = 0 
       while i < len(s):
        # find the index of #, the one prior to it is length integer:
        j = i # move pointer j to i
        while s[j] != "#": #when j is on the length integer, move it to the "#"
            j += 1 
        
        # decode the length
        length = int(s[i:j])

        # slice out the string: from j+1 to j+1+length
        start = j + 1
        end = j + 1 + length
        decoded.append(s[start:end])

        # move pointer i to next encoded string chunk:
        i = end

       return decoded
            

         


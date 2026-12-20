



class Solution:
    def defangIPaddr(self, address: str) -> str:
        s = ""
        for i in range(len(address)):
            if address[i] != ".":
                s += address[i]
            if address[i] == ".":
                s += "[.]"


        return s
address = "255.100.50.0"
object = Solution()
print(object.defangIPaddr(address))

'''
Time Complexity:O(n)
Space Complexity:O(1)

'''


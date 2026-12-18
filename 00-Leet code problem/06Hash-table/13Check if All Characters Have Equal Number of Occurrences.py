class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        if len(s) == 1:
            return True
        
        frq = {}
        for char in s:
            if char in frq:
                frq[char] += 1

            else:
                frq[char] = 1

        ansvalue = []
        for value in frq.values():
            ansvalue.append(value)

        uniquevalue = list(set(ansvalue))

        if len(uniquevalue)==1:
            return True

        return False
    

s="thpixpjtixjhphpjtijtixxih"
object = Solution()
print(object.areOccurrencesEqual(s))

'''
Time Complexity:O(n)
Sapce Complexity:O(n)
'''

'''
You are given a positive integer n.

Your task is to set the rightmost unset bit (0 bit) in the binary representation of n.

Setting a bit means changing it from 0 to 1. Return the resulting integer after performing the operation.

Ignore leading zeros. If every bit in the binary representation of n is already 1, return n unchanged (for example, 3 → 3).

Example 1:
Input: n = 10

Output: 11

Explanation: 10 is 1010 in binary. The rightmost 0 bit is set to 1, producing 1011, which is 11.

Example 2:
Input: n = 13

Output: 15

Explanation: 13 is 1101. Its rightmost unset bit is changed to 1: 1101 -> 1111. Therefore, the result is 15.
'''


class Solution:
    def setRightmostUnsetBit(self, n: int):
        binnum = list(bin(n)[2:])
        
        for i in range(len(binnum)-1,-1,-1):
            if binnum[i] == "1":
                continue

            if binnum[i] == "0":
                binnum[i] = "1"
                break

        final = "".join(binnum)

        return int(final,2)

object = Solution()
n = 10
print(object.setRightmostUnsetBit(n))
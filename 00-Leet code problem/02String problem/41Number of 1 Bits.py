class Solution:
    def hammingWeight(self, n : int) ->int:
        count = 0
        binstr = bin(n)[2:]

        for i in range(len(binstr)):
            if binstr[i] == "1":
                count += 1

        return count

  
object = Solution()
n = 2147483645
print(object.hammingWeight(n))


'''
Time Complexity:O(n)
Space Complexity:O(1)

'''


class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        frq = {}
        for num in nums:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1

        Sum = 0
        for key,value in frq.items():
            if value == 1:
                Sum += key

        return Sum

object = Solution()
nums = [1,2,3,4,5]
print(object.sumOfUnique(nums))

'''
Time Complexity:O(n)
'''
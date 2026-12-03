
# Optimal method
class Solution:
    def movezero(self,nums:list[int]) -> None:
        j = 0
        for i in range(len(nums)):
            if(nums[i]!=0):
                nums[i],nums[j] = nums[j],nums[i]
                j+=1

        return nums        
nums = [1,2,3,4,0,0,20,4,3,0]
obj = Solution()
print(obj.movezero(nums))


# or 

class Solution:
    def Movezeros(self,nums:list[int]) ->list[int]:
        j = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                continue

            else:
                nums[i],nums[j] = nums[j],nums[i]  

                j += 1

        return nums
    
nums = [1,2,3,4,0,0,20,4,3,0]
object = Solution()
print(object.Movezeros(nums))


'''
Time Complexity:O(n)
Space Complexity:O(1)
'''



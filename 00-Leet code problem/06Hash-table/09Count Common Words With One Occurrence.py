class Solution:
    def countWords(self, nums1:list[str], nums2:list[str]) ->int:
        frq1 = {}
        frq2 = {}
        for char in nums1:
            if char in frq1:
                frq1[char] += 1

            else:
                frq1[char] = 1

        for char in nums2:
            if char in frq2:
                frq2[char] += 1

            else:
                frq2[char] = 1

      
        unique1 = []
        unique2 = []
        for key,value in frq1.items():
            if value == 1:
                unique1.append(key)

        for key,value in frq2.items():
            if value == 1:
                unique2.append(key)

        sortednum1 = sorted(unique1)
        sortednum2 = sorted(unique2)
        
        i = 0
        j = 0
        count = 0
      
        while(i<len(sortednum1) and j<len(unique2)):
            if sortednum1[i] == sortednum2[j]:
                
                count += 1
                i += 1
                j += 1

            elif sortednum1[i] < sortednum2[j]:
                i += 1

            else:
                j += 1
        return count

nums1 = ["a","ab"]
nums2 = ["a","a","a","ab"]
object = Solution()
print(object.countWords(nums1,nums2))


'''
Time Complexity:O(nlogn+mlogm)
Space complexity:O(n)
'''


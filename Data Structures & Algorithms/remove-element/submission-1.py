'''
use frequency map and keep track of counts of values including val


then iterate through nums and add values that are not val, afterwards add val frequency number of _


O(n) linear time
O(n) space complexity

bottlenecks of this solution:
- we are doing two passes
'''


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        freqMap = Counter(nums)

        i = 0

        for num in freqMap:
            if num != val:
                nums[i:i+freqMap[num]] = [num] * freqMap[num]
                i += freqMap[num]
        

        return len(nums) - freqMap[val]
            
        
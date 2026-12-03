'''
use frequency map and keep track of counts of values including val


then iterate through nums and add values that are not val, afterwards add val frequency number of _


O(n) linear time
O(n) space complexity

bottlenecks of this solution:
- we are doing two passes
'''


class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        n = len(nums)
        while i < n:
            if nums[i] == val:
                n -= 1
                nums[i] = nums[n]
            else:
                i += 1
        return n
            
        
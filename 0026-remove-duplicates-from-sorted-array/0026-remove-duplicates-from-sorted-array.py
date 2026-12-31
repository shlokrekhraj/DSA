class Solution(object):
    def removeDuplicates(self, nums):
        result = []

        for num in nums:
            if num not in result:
                result.append(num)

        for i in range(len(result)):
            nums[i] = result[i]

        return len(result)
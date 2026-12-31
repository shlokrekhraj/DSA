class Solution(object):
    def countBeautifulPairs(self, nums):
        def digitsum(n):
            total = 0
            while n > 0:
                total += n % 10
                n = n // 10
            return total

        count = 0

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                first = int(str(nums[i])[0])
                last = nums[j] % 10

                a = first
                b = last

                while b != 0:
                    a, b = b, a % b

                if a == 1:
                    count += 1

        return count
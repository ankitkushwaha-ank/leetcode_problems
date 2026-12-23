class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        used = [False] * len(nums)

        def backtrack(path):
            # Base case: a full permutation is formed
            if len(path) == len(nums):
                res.append(list(path))  # append a copy!
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                # 1. Choose
                used[i] = True
                path.append(nums[i])

                # 2. Explore
                backtrack(path)

                # 3. Unchoose (backtrack)
                path.pop()
                used[i] = False

        backtrack([])
        return res
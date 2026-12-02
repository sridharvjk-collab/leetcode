class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        m = len(mat)
        n = len(mat[0])

        left = 0
        right = n - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0
            for i in range(m):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            curr = mat[max_row][mid]
            left_val = mat[max_row][mid - 1] if mid > 0 else -1
            right_val = mat[max_row][mid + 1] if mid < n - 1 else -1

           
            if curr > left_val and curr > right_val:
                return [max_row, mid]

    
            elif curr < right_val:
                left = mid + 1
           
            else:
                right = mid - 1

        return [-1, -1]
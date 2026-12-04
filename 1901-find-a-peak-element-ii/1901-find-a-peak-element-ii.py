
class Solution:
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])
        low, high = 0, n - 1

        while low <= high:
            mid = (low + high) // 2
            max_row = 0

            for i in range(m):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            left = mid > 0 and mat[max_row][mid-1] > mat[max_row][mid]
            right = mid < n-1 and mat[max_row][mid+1] > mat[max_row][mid]

            if not left and not right:
                return [max_row, mid]
            elif left:
                high = mid - 1
            else:
                low = mid + 1

        return [-1, -1]

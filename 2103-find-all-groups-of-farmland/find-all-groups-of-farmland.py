class Solution:
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])

        result = []

        for i in range(m):
            for j in range(n):

                # Check whether this is a top-left corner
                if land[i][j] == 1:

                    # Check top and left neighbors
                    if (i == 0 or land[i - 1][j] == 0) and \
                       (j == 0 or land[i][j - 1] == 0):

                        # Find bottom-right column
                        r = i
                        c = j

                        while c < n and land[r][c] == 1:
                            c += 1

                        # Find bottom-right row
                        while r < m and land[r][j] == 1:
                            r += 1

                        result.append([i, j, r - 1, c - 1])

        return result

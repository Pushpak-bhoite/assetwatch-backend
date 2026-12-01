def numOfPathsToDest(n):
    memo = {}

    def solve(row, col):

        if col > row:
            return 0

        if row == n - 1 and col == n - 1:
            return 1

        if (row, col) in memo:
            return memo[(row, col)]

        memo[(row, col)] = (
            solve(row, col + 1) +
            solve(row + 1, col)
        )

        return memo[(row, col)]

    return solve(0, 0)


print(numOfPathsToDest(4))  # 5


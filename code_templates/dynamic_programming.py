def fn(arr):
    def top_down_dp(state):
        if base_case:
            return 0

        if state in memo:
            return memo[state]

        ans = recurrence_relation(state)
        memo[state] = ans

        return ans

    memo = {}
    return top_down_dp(arr)
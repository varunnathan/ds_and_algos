def fn(arr):
    left = curr = ans = 0
    for right in range(len(arr)):
        # do logic to add arr[right] to curr

        if window_condition_broken:
            # remove arr[left] from curr
            left += 1

        # update ans

    return ans


### Average of all contiguous sub arrays of size k
# O(N)
def avg_subarray_k(arr, k):
    start = 0
    window_sum = 0
    results = []
    for end in range(len(arr)):
        window_sum += arr[end]
        if end >= k - 1:
            results.append(window_sum / k)
            window_sum -= arr[start]
            start += 1
    return results


### Maximum Sum Subarray of Size K
# O(N)
def max_sum_subarray_k(arr, k):
    start = 0
    window_sum = 0
    max_window_sum = 0
    for end in range(len(arr)):
        window_sum += arr[end]
        if end >= k - 1:
            if max_window_sum < window_sum:
                max_window_sum = window_sum
            window_sum -= arr[start]
            start += 1
    return max_window_sum


### smallest subarray with a given sum
import sys


# O(N+N) = O(N) => the inner while loop processes each element only once
def smallest_subarray_sum(arr, target_sum):
    start = 0
    window_sum = 0
    min_window_size = sys.maxsize
    for end in range(len(arr)):
        window_sum += arr[end]
        while window_sum >= target_sum:
            min_window_size = min(min_window_size, end - start + 1)
            window_sum -= arr[start]
            start += 1
    return min_window_size if min_window_size < sys.maxsize else 0


### longest substr with no more than k distinct characters
def longest_substr_k(s, k):
    start = 0
    d = {}
    max_window_len = 0
    for end in range(len(s)):
        d[s[end]] = d.get(s[end], 0) + 1
        while len(d) > k:
            d[s[start]] -= 1
            if d[s[start]] == 0:
                del d[s[start]]
            start += 1
        max_window_len = max(max_window_len, end - start + 1)
    return max_window_len


### Fruits into baskets
"""
Given an array of characters where each character represents a fruit tree, you are given two baskets, \
and your goal is to put the maximum number of fruits in each basket. The only restriction is that each basket can \
have only one type of fruit.

You can start with any tree, but you cant skip a tree once you have started. You will pick one fruit from \
each tree until you cannot, i.e., you will stop when you have to pick from a third fruit type.

Write a function to return the maximum number of fruits in both baskets.
"""
# same as longest substring with no more than 2 distinct characters


### No repeat substring - longest substring with no repeating characters
"""
1. "aabccbb" => 3
-> d={}; end in [0,1,2,3,4,5,6]
-> end = 0; start = 0; d = {'a': 0}; max_len_substr = 0
-> end = 1; max_len_substr = 1; start = 1; d = {'a': 1}
-> end = 2; max_len_substr = 1; start = 1; d = {'a': 1, 'b': 2}
-> end = 3; max_len_substr = 1; start = 1; d = {'a': 1, 'b': 2, 'c': 3}
-> end = 4; max_len_substr = 3; start = 4; d = {'c': 4} 
"""
def longest_substr_without_char_rep(s):
    start = 0
    d = {}
    max_len_substr = 0
    for end in range(len(s)):
        if s[end] in d:
            max_len_substr = max(max_len_substr, end - start)
            start = end
            d = {}
        d[s[end]] = end
    return max_len_substr


# O(N) time and O(K) memory where K is the number of distinct characters in the input string
def longest_substr_without_char_rep_correct(s):
    start = 0
    max_len_substr = 0
    d = {}
    for end in range(len(s)):
        if s[end] in d:
            start = max(start, d[s[end]] + 1)
        d[s[end]] = end
        max_len_substr = max(max_len_substr, end - start + 1)
    return max_len_substr


### Longest substring with all repeating characters if no more than k characters can be replaced
# O(N) time and O(K) memory
def longest_substr_with_char_rep_k(s, k):
    start = 0
    max_char_repeat_cnt = 0
    max_len_substr = 0
    d = {}
    for end in range(len(s)):
        d[s[end]] = d.get(s[end], 0) + 1
        max_char_repeat_cnt = max(max_char_repeat_cnt, d[s[end]])
        if (end - start + 1) - max_char_repeat_cnt > k:
            d[s[start]] -= 1
            start += 1
        max_len_substr = max(max_len_substr, end - start + 1)
    return max_len_substr


### Longest subarray with ones after replacement
"""
Given an array containing 0's and 1's, if you are allowed to replace no more than K 0's with 1's, \
find the length of the longest contiguous subarray having all 1's.
"""
def longest_subarray_with_one(arr, k):
    start = 0
    max_len_subarray = 0
    max_cnt = 0
    for end in range(len(arr)):
        if arr[end] == 1:
            max_cnt += 1
        if (end - start + 1) - max_cnt > k:
            if arr[start] == 1:
                max_cnt -= 1
            start += 1
        max_len_subarray = max(max_len_subarray, end - start + 1)
    return max_len_subarray


### Permutation in a string
"""
Idea:
1. Add all characters in the given pattern into a hashmap along with their frequencies
2. Iterate through the given string adding characters into the sliding window one by one
3. If the character in the string that's added in the sliding window is also present in the pattern, decrement from the hashmap
4. If the char frequency of any character in the hasmpa becomes zero, there's a complete match
5. If the window size is greater than the length of the pattern, shrink the window to make it equal to the length of the
pattern. In addition, if the character going out was part of the pattern, put it back in the hashmap
"""
# O(N+M)
def is_permutation_present_str(s, permutation):
    d = {}
    for c in permutation:
        d[c] = d.get(c, 0) + 1

    start = 0
    n_matches = 0
    for end in range(len(s)):
        c = s[end]

        if c in d:
            d[c] -= 1
            if d[c] == 0:
                n_matches += 1

        if (c in d and d[c] < 0) or (end - start + 1 > len(permutation)):
            if s[start] in d:
                if d[s[start]] == 0:
                    n_matches -= 1
                d[s[start]] += 1
            start += 1

        if n_matches == len(d):
            return True

    return False


### print anagrams of a pattern in a string
def anagrams_of_pattern_str(s, pattern):
    d = {}
    for c in pattern:
        d[c] = d.get(c, 0) + 1

    start = 0
    res = []
    n_matches = 0
    for end in range(len(s)):
        c = s[end]

        if c in d:
            d[c] -= 1
            if d[c] == 0:
                n_matches += 1

        if (c in d and d[c] < 0) or (end - start + 1 > len(pattern)):
            start_c = s[start]
            start += 1
            if start_c in d:
                if d[start_c] == 0:
                    n_matches -= 1
                d[start_c] += 1

        if n_matches == len(d):
            res.append(start)

    return res


### Smallest substring containing all the characters in the pattern
def smallest_substr_with_pattern(s, pattern):



### Words Concatenation
"""
Given a string and a list of words, find all the starting indices of substrings in the given string that are
a concatenation of all the given words exactly once without any overlapping of words.
It is given that all words are of the same length.
"""
# Need better understanding
def word_concatenation(s, word_lst):
    if not word_lst or len(word_lst[0]) == 0:
        return []

    word_freq = {}
    for word in word_lst:
        word_freq[word] = word_freq.get(word, 0) + 1

    res = []
    word_count = len(word_lst)
    word_len = len(word_lst[0])
    for i in range(len(s) - word_count * word_len + 1):
        words_seen = {}
        for j in range(word_count):
            next_word_idx = i + j * word_len
            word = s[next_word_idx: next_word_idx + word_len]

            if word not in word_freq:
                break

            words_seen[word] = words_seen.get(word, 0) + 1

            if words_seen[word] > word_freq[word]:
                break

            if j + 1 == word_count:
                res.append(i)

    return res








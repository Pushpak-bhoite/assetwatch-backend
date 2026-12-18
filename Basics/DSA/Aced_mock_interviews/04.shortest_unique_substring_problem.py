# https://www.aced.io/practice/prepare/smallest-substring-of-all-characters

# Smallest Substring of All Characters
# Given an array of unique characters arr and a string str, Implement a function getShortestUniqueSubstring that finds the smallest substring of str containing all the characters in arr. Return "" (empty string) if such a substring doesn’t exist.

# Come up with an asymptotically optimal solution and analyze the time and space complexities.

# Example:

# input:  arr = ['x','y','z'], str = "xyyzyzyx"

# output: "zyx"



from typing import List

def get_shortest_unique_substring(arr: List[str], str: str) -> str:
    i = 0
    j = 0
    subStr = ""
    smallStr = ""
    # cnt = len(str)
    while  j < len(str):  
        subStr += str[i:j+1] ### **************Important part

        flag = True
        # check condition
        for char in arr:
            if char in subStr:
                flag = True
            else:
                flag = False
                break
        if flag == False:
            j += 1 
        else : 
            if not smallStr or len(subStr) < len(smallStr):
                smallStr = subStr
            i += 1
            subStr = subStr[1:]

    return smallStr

print(get_shortest_unique_substring(['x', 'y', 'z'], "xyyzyzyx"))





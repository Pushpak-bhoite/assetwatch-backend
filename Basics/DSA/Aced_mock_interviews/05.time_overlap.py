# https://www.aced.io/practice/prepare/insert-interval
# i couldn't solve this problem yet 


from typing import List

def insert(intervals: List[List[int]], new_interval: List[int]) -> List[List[int]]:
    if not intervals:
        return [new_interval]

    i = 0
    result = []
    store_index = 0
    flag = False
    n = len(intervals)

    if new_interval[0] < intervals[0][0] :
        print("======if")
        intervals.insert(0, new_interval)
        return intervals
    elif new_interval[0] > intervals[-1][1]:
        # result =  intervals.insert(-1, new_interval)
        print(intervals)
        intervals.append( new_interval)
        print("======else")
        return intervals


    while i <  n :
        if new_interval[0] >= intervals[i][0] and  new_interval[0] <= intervals[i][1]:
            result.append([intervals[i][0]])
            store_index = i
            i += 1
            print("result->", result)
            while i < n:
                if new_interval[1] < intervals[i][0]:
                    
                    print("result-while->", result)
                    break
                if new_interval[1] >= intervals[i][0] and new_interval[1] <= intervals[i][1]:
                    result[store_index].append(intervals[i][1])
                    flag = True
                    i += 1
                    print("break->", i)
                    break
                else:
                    i += 1

        else :
            print(i)
            result.append(intervals[i])
            i += 1

    if flag == False:
        
        # second_idx = intervals[store_index][1]
        result[store_index].append(new_interval[1])
    return result
# debug your code below
intervals = [[3,5]]
new_interval =  [1,2]
print(insert(intervals, new_interval))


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
















#============== Jieli chen solution ===================

#include <iostream>
#include <string>
#include <vector>

# using namespace std;

# vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
#     // your code goes here
#     /*
#      1. given non overloapped intervals and a new interval
#      intervals = [[1, 3], [6, 9]], new_interval = [2, 5]

#      after merge [[1, 3], [2, 5] [6, 9]],

#            [1, 5], [6, 9]

#     2. s sorted by start time

#     3. S
#     - 1. binary serach to find the largest start time <= internal start time
#     - 2. merge the possble overlapped intervals
#     logn + o(n) worse case

#     TC: o(n)
#     SC: o(1)
#     */

#     int indexToInsert = searchIndex(intervals, newInterval);


#     vector<vector<int>> result;
#     vector<int> curr;
#     vector<int> prev;

#     int n = (int)(intervals.size());

#     if (indexToInsert == -1) {
#         prev = newInterval;
#     }

#     for (int i = 0; i < n; i++) {
#         if (i < indexToInsert) {
#             result.push_back(intervals[i]);
#         }

#         if (i == indexToInsert) {
#             curr = intervals[i];
#             if (curr[1] < newInterval[0]) {
#                 // no overlap
#                 result.push_back(curr);
#                 curr = newInterval;
#             } else {
#                 curr[0] = min(curr[0], newInterval[0]);
#                 curr[1] = max(curr[1], newInterval[1]);
#                 prev = curr;
#             }
#         } else if (i > indexToInsert) {
#             // check if there curr and intervals[i]
#             curr = intervals[i][0];
#             if (prev[1] < curr[0]) {
#                 result.push_back(prev); // no overlap
#             } else {
#                 // overlap
#                 curr[0] = min(curr[0], prev[0]);
#                 curr[1] = max(curr[1], prev[1]);
#             }
#             prev = curr;
#         }
#     }

#     int searchIndex(vector<vector<int>>& lists, vector<int>& interval) {
#         int n = (int)(lists.size());

#         int left = 0, right = n - 1;

#         while (left < right - 1) {
#             int mid = left + (right - left) / 2;

#             if (lists[mid][0] <= inerval[0]) {
#                 left = mid;
#             } else {
#                 right = mid + 1;
#             }
#         }

#         if (lists[right][0] <= inteval[0]) {
#             return right;
#         }
#         if (lists[left][0] <= interval[0]) {
#             return left;
#         }

#         return -1;
#     }

#     result.push_back(prev);
#     // pushpak
#     return result;
# }

# int main() {
#     // debug your code below
#     vector<vector<int>> intervals = {{1, 3}, {6, 9}};
#     vector<int> newInterval = {2, 5};
#     vector<vector<int>> result = insert(intervals, newInterval);
#     for (const auto& row : result) {
#         for (const auto& x : row) cout << x << " ";
#         cout << endl;
#     }
#     return 0;
# }


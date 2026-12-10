def solution(arr, queries) :
    for s, e, k in queries:
        for i in range(len(arr)):
            if s <= i and i <= e :
                if i % k == 0 :
                    arr[i] += 1
    return arr

print(solution([0, 1, 2, 4, 3]))
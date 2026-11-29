#max sum sliding window

# numbers = [2,1,5,1,3,2]
# k=3

# def max_window_sum(numbers, k):
#     i=0
#     jasti=0
#     while i<len(numbers)-k+1:
#         j=i
#         sum=0
#         while j-i<k:
#             sum+=numbers[j]
#             jasti=max(jasti,sum)
#             print(jasti)
#             j+=1
#         i+=1
#     return jasti

# print(max_window_sum(numbers, k))


# def max_window_sum(numbers, k):
#     window_sum=sum(numbers[:k])
#     maximun=window_sum

#     for i in range(k, len(numbers)):
#         window_sum = window_sum - numbers[i-k]+numbers[i]
#         maximun = max(maximun, window_sum)

#     return maximun

# print(max_window_sum(numbers, k))


numbers =[1,2,3,4,5]
k=2

#minimum sum of subarray
def min_winodw_sum(numbers, k):
    window_sum = sum(numbers[:k])
    minimum = window_sum

    for i in range(k, len(numbers)):
        window_sum = window_sum - numbers[i-k]+numbers[i]
        minimum = min(minimum, window_sum)

    return minimum

print(min_winodw_sum(numbers,k))

    


    
# numbers = [6,1,2,8,4,0]

# def longest_consecutive_sequence(numbers):
#     if not numbers:
#         return 0
    
#     numbers_set = set(numbers)
#     longest =0

#     for num in numbers_set:
#         if num - 1 not in numbers_set:
#             current = num
#             count = 1

#             while current+1 in numbers_set:
#                 current+=1
#                 count+=1

#             longest = max(longest,count)
#     return longest            

# print(longest_consecutive_sequence(numbers))


#remove duplicate numbers

numbers = [1, 2, 2, 3, 4, 4, 5]

def remove_duplicate_numbers(numbers):

    seen = set()
    result=[]
    for num in numbers:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

print(remove_duplicate_numbers(numbers))        
        








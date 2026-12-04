# exercise 1
def combine_lists(list1, list2):
    combined = list1 + list2
    print(combined)


list1 = [1, 2, 3, 4]
list2 = ["Red", "Green", "Black"]

# combine_lists(list1, list2)

# exercise 2
def check_list(list1, list2):
    for i in list1:
        if i in list2:
            print(i)
list_a = [1, 2, 3, 4, 5]
list_b = [3, 4, 5, 6, 7]

# check_list(list_a, list_b)

# exercise 3
def is_palindrome(list1):
    if list1 == list1[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")
list_c = [1, 2, 3, 2, 1]
# is_palindrome(list_c)

# exercise 4
def named_second_largest(lst):
    largest_number = max(lst)
    second = 0
    for num in lst:
        if num != largest_number:
            if num > second:
                second = num
    return second

lst_a = [10, 3, 8, 10, 2]
# print(named_second_largest(lst_a))

# exercise 5
def filter_range(lst):
    new_lst = []
    for i in lst:
        if i >=10 and i <=50:
            new_lst.append(i)
    return new_lst

sayilar = list(range(151))
# print(filter_range(sayilar))


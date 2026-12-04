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



#SINAV

# soru1


def interleaveStrings(s1, s2):
    result = ""
    for i in range(len(s1)):
        result += s1[i] + s2[i]
    return result

# soru2

def factorial(n):
    factorial = 1
    for i in range(1, n + 1):
        factorial = factorial * i
    return factorial

def isStrong(n):
    total = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total += factorial(digit)
        temp //= 10
    return total == n

# soru3

passed = 0
failed = 0
total_score = 0

while True:
    score = int(input("Enter score: "))
    if score == -1:
        break
    if score >= 60:
        passed += 1
    else:
        failed += 1
    total_score += score

total_students = passed + failed

if total_students == 0:
    print("No scores entered")
else:
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Average: {total_score / total_students}")


# soru4
def modify(x, numbers):
    x += 5
    numbers[0] = x
    numbers.append(x * 2)
    return x
a = 3
list1 = [1, 2, 3]
list2 = list1
list3 = list1[:]
b = modify(a, list1)
list2[1] = a + b
list3.append(b)
print(a, b)
print(list1)
print(list2)
print(list3)

# 3 8
# [8, 11, 3, 16]
# [8, 11, 3, 16]
# [1, 2, 3, 8]

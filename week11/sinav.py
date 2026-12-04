# soru1
from tempfile import tempdir


def interleaveStrings(s1, s2):
    result = ""
    for i in range(len(s1)):
        result += s1[i] + s2[i]
    return result

# soru2

def factorial(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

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

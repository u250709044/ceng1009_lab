from unittest import result


def divided(a,b):
    try:
        print("Başlıyor")
        result = a / b
        print("Sonuç:",result)
    except ZeroDivisionError:
        print("Sıfıra bölünemez!")
    print("Bitti")

# divided(10,4)
# divided(5,0)


def readposint():
    while True:
        text = input("Enter a positive integer: ")
        try:
            n = int(text)
            if n > 0:
                return n
            else:
                print("This number is not positive")

        except ValueError:
            print("This  is not an integer")

# number = readposint()
# print("Your number is ", number)


def calculate(text):
    parts = text.split()
    if len(parts) != 3:
        return "Wrong expression"
    op = parts[1]
    try:
        a = float(parts[0])
        b = float(parts[2])
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = a / b
        else:
            return "Wrong operator"
    except ValueError:
        return "Its not a number"
    except ZeroDivisionError:
        return "You can't divide by zero"
    return result

# while True:
#     text = input("Operation (to quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text))

def process(data, index):
    try:
        value = data[index]
        result = 100 / value
    except IndexError:
        print("Geçersiz indeks")
    except ZeroDivisionError:
        print("Sıfıra bölme")
    else:
        print("Sonuç:", result)
    finally:
        print("İşlem tamam")
nums = [4, 0, 5]
process(nums, 0)
process(nums, 1)
process(nums, 7)


def totalCost(prices, cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            price = prices[item]
            total = total + price * quantity
        except ValueError:
            print("Geçersiz adet:", item)
        except KeyError:
            print("Fiyat listesinde yok:", item)
    return total


prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

print(totalCost(prices, cart))




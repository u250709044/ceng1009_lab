# exercise1

dictionary = {}
# word = input("Please enter a sentence: ")

def lettertable(string, dictionary):
    for char in string:
        char_l = char.lower()
        if char_l.isalpha():
            if char_l in dictionary:
                dictionary[char_l] += 1
            else:
                dictionary[char_l] = 1
    for key, value in sorted(dictionary.items()):
        print(key, value)
# lettertable(word, dictionary)

# exercise2

def add_fruit(inventory, fruit, quantity=0):
    if fruit in inventory:
        inventory[fruit] += quantity
    else:
        inventory[fruit] = quantity


new_inventory = {}
# add_fruit(new_inventory, 'strawberries', 10)
# print('strawberries' in new_inventory)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'strawberries', 25)
# print(new_inventory['strawberries'])
# add_fruit(new_inventory, 'bananas')
# print(new_inventory['bananas'])

# exercise3

pirate_dict = {
    "sir": "matey",
    "hotel": "fleabag inn",
    "student": "swabbie",
    "boy": "matey",
    "madam": "proud beauty",
    "professor": "foul blaggart",
    "hello": "avast",
    "students": "swabbies"
}

def translator(sentence):
    sentence_l = sentence.lower()
    translated_word = []
    for word in sentence_l.split():
        if word in pirate_dict:
            translated_word.append(pirate_dict[word])
        else:
            translated_word.append(word)
    return " ".join(translated_word)

# print(translator("hello there students"))

grades = {
    "Ayşe": [85, 92, 78],
    "Mehmet": [55, 61, 48],
    "Zeynep": [90, 88, 95],
    "Can": [70, 65, 80]
}


def average(scores):
    total = 0
    for s in scores:
        total += s
    return total / len(scores)


def getGrade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

def topStudents(scores):
    best = None
    for name in grades:
        if best == None or average(grades[name]) > average(scores[best]):
            best = name
    return best

def reportCard(grades):
    for name in grades:
        avg = average(grades[name])
        print(name, round(avg , 1), getGrade(avg))

# reportCard(grades)
# print(f"Best grade: {topStudents(grades)}")










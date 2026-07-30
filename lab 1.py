def solution(inputString):
    reversedString = ""

    for i in inputString:
        reversedString = i + reversedString

    if inputString == reversedString:
        return True
    else:
        return False


print(solution("aabaa"))
print(solution("abac"))
print(solution("a"))
True
False
True
#another solution for task1
def solution(inputString):
    if inputString == inputString[::-1]:
        return True
    else:
        return False

print(solution("aabaa"))
print(solution("abac"))
print(solution("a"))    
True
False
True
#task2

lst1 = [1, 2, 3]
lst2 = [4, 5, 6]

print(lst1 + lst2)
[1, 2, 3, 4, 5, 6]
#task3
def solution(names):
    names.sort()          
    result = {}           

    for name in names:
        first = name[0]   

        if first not in result:
            result[first] = []   

        result[first].append(name)   

    return result
names = ["Ali", "Ahmed", "Mona", "Mai", "Sara", "Salma"]

print(solution(names))
{'A': ['Ahmed', 'Ali'], 'M': ['Mai', 'Mona'], 'S': ['Salma', 'Sara']}
#task4

name = input("Enter your name: ")

while name == "" or name.isdigit():
    name = input("Please enter a valid name: ")

email = input("Enter your email: ")

print("Name:", name)
print("Email:", email)

'''
number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is even")
elif number % 2 == 1:
    print(f"{number} is odd")
else:
    print("Invalid input")

'''

'''
score = int(input("Enter your score: "))
if score >= 90 and score <= 100:
    print("Grade: A")
elif score >= 80 and score <= 89:
    print("Grade: B")
elif score >= 70 and score <= 79:
    print("Grade: C")
elif score >= 60 and score <= 69:
    print("Grade: D")
elif score < 60 and score >= 0:
    print("Grade: F")
else:
    print("Invalid score")  
'''


# age = 18
# status = "Adult" if age >= 18 else "Minor"
# print(status)

'''
numbers = [1, 2, 3, 4, 5]
modified_numbers = [x + 10 if x % 2 == 0 else x-1 for x in numbers]
print(modified_numbers)

'''
'''
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
'''
'''
iterible = range(1, 10)
for i in iterible:
    print(i)
'''
"""
i = 0
while i < 5:
    i += 1
    print(i)
"""
"""
iterible = range(1, 10)
for i in iterible:
    if i == 5:
        break
    print(i)
"""
    
for number in range(1, 11):
    if number == 5:
        continue
    print(number)

inventory = {"apples":18,"banana": 10}
for key, value in inventory.items():
    print(f"Key = {key}, value = {value}")


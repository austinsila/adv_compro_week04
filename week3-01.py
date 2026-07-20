'''
hungry = input("Are you hungry? (y/n): ")
print(f"Answer is {hungry}")

if hungry == "y":
    print("Feed me")
elif hungry == "n":
    print("I'm not hungry")
else:
    print("Invalid input")
'''

# iterible = [0, 1, 2, 3, 4]
# iterible = range(5)
# iterible = range(2, 7)
'''
iterible = range(1, 10, 2)
for i in iterible:
    print(i)
    print(f"Number is {i}.")
'''

'''
i = 0
while i < 5:
    i += 1
    if i == 3:
        break
    print(i)
'''
# is_correct = True if 1 > 2 else False # One line if-else 
# is_correct = "Yes" if 1 > 2 else "No" 
# print(is_correct)

# numbers = [1, 2, 3, 4, 5]
# squares = [n**2 for n in numbers]
# print(squares)

numbers = [1, 2, 3]
# squares = ["Yes" if n == 2 else "No" for n in numbers]
squares = [n for n in numbers if n != 2] # List comprehension with condition
print(squares)
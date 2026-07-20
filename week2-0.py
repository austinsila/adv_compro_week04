age = 25
height = 5.9
name = "Austin"
is_student = True
print(age)
print(type(age))
print(height)
print(type(height))
print(name)
print(type(name))
print(is_student)
print(type(is_student))

Bb = "Python programming is fun"
Cc = Bb.upper()
print(Cc)

Bb = "Python programming is awesome"
Dd = Bb.split()
print(Dd)

colors = ["red", "green", "blue"]
print(colors)
colors.append("yellow")
colors.append("purple")
print(colors)
print(len(colors))

animals = ["cat", "dog", "rabbit", "bird", "fish"]
animals.remove("rabbit")
print(animals)

numbers = [1, 2, 4, 5, 6]
numbers.insert(2, 3)
print(numbers)
numbers.insert(0, 0)
print(numbers)

cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
new_city = cities.pop(4)
print(new_city)
print(cities)

numbers = [88, 92, 75, 89, 78]
sorted_numbers = sorted(numbers)
new_sorted_numbers = sorted(numbers, reverse=True)
print(sorted_numbers)
print(new_sorted_numbers)

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
sorted_names = sorted(names)
new_sorted_names = sorted(names, reverse=True)
print(sorted_names)
print(new_sorted_names)

fruits = ["banana", "apple", "cherry"]
fruits.append("orange")
fruits.remove("banana")
sorted_fruits = sorted(fruits)
print(sorted_fruits)
print(len(sorted_fruits))

letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
print(letters[0:5])
print(letters[5:10])
new_sorted_letters = sorted(letters, reverse=True)
print(new_sorted_letters)


students = {"name": "Austin", "age": 19, "grade": 3.5}
print(students)
students = {"name": "Austin", "age": 19, "grade": 3.5, "school": "KMITL"}
new_value = students.pop("grade")
print(new_value)
print(students)
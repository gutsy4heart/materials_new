# int (целое число) 1...
# str (строка) "Kristina" 'A'
# float (дробное/вещественное число) 1.75
# bool (логический тип) True False
# lst (список) [5,9,2,5] ["Hello", "Kristina"]

# name = "Kristina"
# age = 20
# dateOfBirth = "17 july"
# is_student = True
# print("name:", name)
# print(f"age: {age}")
# print(f"Date of Birth: {dateOfBirth}")
# print(f"Are you a student? {is_student}")
#
# print("------------------------------")
# print("\n" + "-" * 30 + "\n")
# name = "Murad"
# age = 23
# dateOfBirth = "26 march"
# is_student = False
# print("name:", name)
# print(f"age: {age}")
# print(f"Date of Birth: {dateOfBirth}")
# print(f"Are you a student? {is_student}")
#
# print("\n" + "-" * 42 + "\n")


# # escape sequences
# # \n -> new line
# # \t -> tabulation
# print("Hello\tWorld")
# #\r - remove
# print("Hello\rWorld")
# # \b - backspace
# print("Hello\bWorld")
#

# Varibales and it types
# name = "Murad"
# age = 23
# dateOfBirth = "26 march"
# is_student = False
#
# print(type(name))
# print(type(age))
# print(type(is_student))


# input
# username = input("Enter your username: ")
# password = input("Enter your password: ")
#
# print(username)
# print(password)

# a = int(input("a = "))
# b = int(input("b = "))
# print(f"a + b = {a + b}")
# print(f"a - b = {a - b}")
# print(f"a * b = {a * b}")
# print(f"a / b = {a / b}")
# print(f"a // b = {a // b}")
# print(f"a % b = {a % b}")
# print(f"a ** b = {a ** b}")


# =, ==, !=
# a = 5 -> prisvoeniye
# if 5 == 5: -> True  if 5 == 6: -> False -> sravneniye
# if 5 != 5: -> False  if 5 != 6: -> True
# a = int(input("a = "))
# if a % 2 != 0:
#     print("Odd number")
# else:
#     print("Even number")

# number = int(input("Enter value: "))
# if number > 0:
#     print("Positive")
# elif number < 0:
#     print("Negative")
# else:
#     print("Zero")


# x = float(input("Enter the first number: "))
# op = input("Operation(+,-,*,/): ")
# y = float(input("Enter the second number: "))
#
# if op == "+":
#     print(f"Result: {x + y}")
# elif op == "-":
#     print(f"Result: {x - y}")
# elif op== "*":
#     print(f"Result: { x * y}")
# elif op == "/":
#     if y == 0:
#         print("Cannot divide by zero")
#     print(f"Result: {x / y}")
# else:
#     print("Incorrect operation")



# print("Добро пожаловать в KinoTochka")
# age = int(input("Твой возраст: "))
# genre = input("Жанр(shonen / romance/ horror / comedy): ")
# time_slot = input("Время(morning/day/evening): ")
# student_answer = input("Ты студент?(yes/no): ")
#
# if genre == "horror" and age < 18:
#     print("Horror только 18+! Жанр заменен на comedy")
#     genre = "comedy"
#
# if genre == "shonen":
#     price = 6
# elif genre == "romance":
#     price = 5
# elif genre == "horror":
#     price = 7
# elif genre == "comedy":
#     price = 5
# else:
#     print("Неизвестный жанр -> ставлю shonen  по умолчанию")
#     genre = "shonen"
#     price = 6
#
# if time_slot == "morning":
#     price -= 1
# elif time_slot == "evening":
#     price += 2
# else:
#     price += 0
#
# if student_answer:
#     price -= 1
#
# if age <= 12:
#     price -= 1
# elif age >= 60:
#     price -= 1
#
# print("\n---------Чек---------")
# print(f"Жанр: {genre}")
# print(f"Время: {time_slot}")
# print(f"Итоговая цена: {price}$")



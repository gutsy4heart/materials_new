# i = 1
# while i <= 5:
#     print(i)
#     i += 1


# num = 2
# while num <= 20:
#     print(num)
#     num += 2


# count = 5
# while count > 0:
#     print(count)
#     count -= 1

# i = 0
# while i < 10:
#     i += 1
#     if i == 5:
#         continue
#     print(i)

# i = 1
# while True:
#     print(i)
#     if i == 5:
#         break
#     i += 1


# number = int(input("Enter the value: "))
# count = 0
# while number > 0:
#     number //= 10
#     count += 1
# print(f"Count: {count}")

# num = int(input("Enter the digit: "))
# i = 1
# while i <= 10:
#     print(f"{num} * {i} = {num * i}")
#     #print(num, "*", i, "=", num*i)
#     i += 1

# while True:
#     print("\n----Calculator----")
#     print("1. Add")
#     print("2. Subtraction")
#     print("3. Multiply")
#     print("4. Divide")
#     print("5. Exit")
#     choice = input("Select operation: ")
#     if choice == "5":
#         print("Bye bye. App closed")
#         break
#     if choice == "1" or choice == "2" or choice == "3" or choice == "4":
#         # or -> True          False             False             False  => True
#         # and -> False          True             True             True  => False
#         num1 = int(input("Enter the first number: "))
#         num2 = int(input("Enter the second number: "))
#
#         if choice == "1":
#             print(f"Result: {num1 + num2}")
#         elif choice == "2":
#             print(f"Result: {num1 - num2}")
#         elif choice == "3":
#             print(f"Result: {num1 * num2}")
#         elif choice == "4":
#             if num2 == 0:
#                 print("Cannot divide by zero")
#                 continue
#             print(f"Result: {num1 / num2}")
#     else:
#         print("Incorrect choice. Please try again.")

# balance = 1000
# while True:
#     print("\n---Банкомат---")
#     print("1. Посмотреть баланс")
#     print("2. Пополнить счет")
#     print("3. Снять деньги")
#     print("4. Выход")
#
#     choice = input("Выберите действие: ")
#     if choice == "1":
#         print(f"Ваш баланс: {balance}")
#     elif choice == "2":
#         amount = int(input("Введите сумму пополнения: "))
#         if amount > 0:
#             balance += amount
#             print("Счет пополнен!")
#             print(f"Ваш баланс: {balance}")
#         else:
#             print("Сумма должна быть больше 0")
#     elif choice == "3":
#         amount = int(input("Введите сумму снятия: "))
#         if amount <= 0:
#             print("Сумма должна быть больше 0")
#         elif amount > balance:
#             print("Недостаточно средств")
#         else:
#             balance -= amount
#             print("Деньги сняты")
#             print(f"Новый баланс: {balance}")
#     elif choice == "4":
#         print("Спасибо за использования банкомата!")
#         break
#     else:
#         print("Неверный выбор. Попробуйте снова.")



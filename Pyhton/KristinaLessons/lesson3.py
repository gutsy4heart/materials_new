# for i in range(0, 6): # range(start, end)
#     print(i)
from operator import length_hint

# start = 1
# end = 6
# for i in range(start, end + 1):
#     print(i)


# for i in range(1,10,2): # range(start, end, steps)
#     print(i)


# for i in range(2,10,2): # range(start, end, steps)
#     print(i)

# start = 0
# end = 10
# for i in range(end, start - 1, -1):
#     print(i)

# for i in range(1,6):
#     print(f"Число: {i} Квадрат: {i ** 2}")


# for i in range(3):
#     for j in range(5):
#         print("*", end="")
#     print()



# while True:
#     print("\n====Math helper====")
#     print("1. Show digits from 1 to n")
#     print("2. Sum digits from 1 to n")
#     print("3. Multiplication table")
#     print("4. Show even digits to n")
#     print("5. Exit")
#     choice = int(input("Choose option: "))
#
#     if choice == 1:
#         n = int(input("Enter n = "))
#         print("Digits from 1 to n")
#         for i in range(1, n + 1):
#             print(i)
#     elif choice == 2:
#         n = int(input("Enter n = "))
#         summa = 0
#         for i in range(1, n + 1):
#             summa += i
#         print(f"Summ form 1 to {n} = {summa}")
#     elif choice == 3:
#         n = int(input("Enter digit for multiplication table: "))
#         for i in range(1,11):
#             print(f"{n} x {i} = {n * i}")
#
#     elif choice == 4:
#         n = int(input("Enter n = "))
#         print(f"Even digits to {n}")
#         for i in range(2,n+1,2):
#             print(i)
#     elif choice == 5:
#         print("Bye bye")
#         break
#     else:
#         print("Incorrect choice")


# length = int(input("Enter length of password: "))
# password = ""
#
# for i in range(length):
#     if i % 4 == 0:
#         password += "X"
#     elif i % 4 == 1:
#         password += "7"
#     elif i % 4 == 2:
#         password += "$"
#
#     else:
#         password += "m"
# print(f"Generated password: {password}")


# count = int(input("Сколько разных товаров вы купите? "))
# total = 0
# print("\n====ЧЕК====")
# for i in range(1, count + 1):
#     name = input(f"Введите название товара {i}: ")
#     price = float(input(f"Введите цену за 1 шт. товара {i}: "))
#     amount = int(input(f"Введите количество товара {i}: "))
#     item_total = price * amount
#     total += item_total
#     print(f"{i}. {name} | {amount}шт. | {price}€ | Сумма: {item_total}€")
#
# discount = 0
# if total >= 20:
#     discount = total * 0.1
# final_total = total - discount
# print("===============")
# print(f"Сумма без скидки: {total}€")
# print(f"Скидка: {discount}%")
# print(f"К оплате: {final_total}")

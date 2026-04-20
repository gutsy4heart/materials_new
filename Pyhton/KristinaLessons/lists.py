# numbers = [10,30,50]
# print(numbers)

# fruits = ["banana", "apple", "cherry"]
# print(fruits)

# mix = ["Cherry", 5.3, "Banana", 5, "Apple", True]
# for i in mix:
#     if i == 5.3:
#         print(i)
# print(mix)
# mix[0] = "Kiwi"
# print(mix)

# lst = ["Berlin", "Tallinn", "Riga", "Prague"]

# print(lst[-2])
# print(len(lst))
# print(lst[-1])
# print(lst[1:6])


# append()
lst = ["Berlin", "Tallinn", "Riga", "Prague"]
# lst.append("Baku")
# print(lst)

# insert()
# lst.insert(5, "Krakow")
# lst.insert(6, "Krakow")
# print(lst)

# remove()
# lst.remove("Prague")
# print(lst)

# pop()
# lst.pop()
# lst.pop(2)
# print(lst)

# sort()
# lst.sort()
# print(lst)

# reverse()
# lst.reverse()
# print(lst)

lst.append("Krakow")
lst.append("Krakow")

# count()
# print(lst.count("Krakow"))

#index()
# lst = ["Berlin", "Tallinn", "Riga", "Prague", "Krakow", "Krakow"]
# print(lst.index("Krakow"))

# clear()
# print(lst)
# lst.clear()
# print(lst)


# for i in lst:
#     print(f"City: {i}")


# lst1 = ["Germany", "Estonia", "Latvia", "Czech Republic", "Poland", "Poland"]
# lst2 = ["Berlin", "Tallinn", "Riga", "Prague", "Krakow", "Krakow"]
#
# # res = lst1 + lst2
# print(lst1 * 5)
# print(lst1)


# lst_num = [1,2,3,43,59,16,92,70,15,2,5,656,23]
# min(), max(), sum()
# print(min(lst_num))
# print(max(lst_num))
# print(sum(lst_num))




# shopping_list = []
#
# while True:
#     print("\n----Список покупок----")
#     print("1. Показать список")
#     print("2. Добавить товар")
#     print("3. Удалить товар")
#     print("4. Выход")
#     choice = input("Выберите действие: ")
#     if choice == "1":
#         if len(shopping_list) == 0:
#             print("Список пока пуст")
#         else:
#             print("\nВаш список покупок: ")
#             for i in range(len(shopping_list)):
#                 print(f"{i + 1}. {shopping_list[i]}")
#     elif choice == "2":
#         item = input("Введите название товара: ")
#         shopping_list.append(item)
#         print("Товар добавлен!")
#     elif choice == "3":
#         if len(shopping_list) == 0:
#             print("Список пока пуст")
#         else:
#             print("\nТекущий список:")
#             for i in range(len(shopping_list)):
#                 print(f"{i + 1}. {shopping_list[i]}")
#
#             number = int(input("Введите номер товара для удаления: "))
#
#             if 1 <= number <= len(shopping_list):
#                 removed_item = shopping_list.pop(number - 1)
#                 print(f"Товар удален!")
#             else:
#                 print("Неверный номер")
#     elif choice == "4":
#         print("Программа завершена!")
#         break
#     else:
#         print("Неверный выбор. Попробуйте еще раз. ")


# tasks = []
#
# while True:
#     print("\n--- Список дел ---")
#     print("1. Показать дела")
#     print("2. Добавить дело")
#     print("3. Выполнить дело")
#     print("4. Удалить дело")
#     print("5. Выход")
#
#     choice = input("Выберите действие: ")
#
#     if choice == "1":
#         if len(tasks) == 0:
#             print("Список дел пуст.")
#         else:
#             print("\nВаши дела:")
#             for i in range(len(tasks)):
#                 print(f"{i + 1}. {tasks[i]}")
#
#     elif choice == "2":
#         task = input("Введите новое дело: ")
#         tasks.append(task)
#         print("Дело добавлено.")
#
#     elif choice == "3":
#         if len(tasks) == 0:
#             print("Список дел пуст.")
#         else:
#             print("\nСписок дел:")
#             for i in range(len(tasks)):
#                 print(f"{i + 1}. {tasks[i]}")
#
#             number = int(input("Введите номер выполненного дела: "))
#
#             if 1 <= number <= len(tasks):
#                 completed = tasks[number - 1]
#                 tasks[number - 1] = completed + " [Выполнено]"
#                 print("Дело отмечено как выполненное.")
#             else:
#                 print("Неверный номер.")
#
#     elif choice == "4":
#         if len(tasks) == 0:
#             print("Удалять нечего, список пуст.")
#         else:
#             print("\nСписок дел:")
#             for i in range(len(tasks)):
#                 print(f"{i + 1}. {tasks[i]}")
#
#             number = int(input("Введите номер дела для удаления: "))
#
#             if 1 <= number <= len(tasks):
#                 deleted = tasks.pop(number - 1)
#                 print(f"Удалено: {deleted}")
#             else:
#                 print("Неверный номер.")
#
#     elif choice == "5":
#         print("Программа завершена.")
#         break
#
#     else:
#         print("Неверный выбор.")
# spisok = [
#     {"name": "Аня", "dept": "1", "salary": 100000},
#     {"name": "Иван", "dept": "1", "salary": 20450},
#     {"name": "Олег", "dept": "2", "salary": 134550},
#     {"name": "Мария", "dept": "2", "salary": 234534550},
# ]
# summa = {}
# lyudi = {}
# for chelovek in spisok:
#     otdel = chelovek["dept"]
#     zarplata = chelovek["salary"]
#     summa[otdel] = summa.get(otdel, 0) + zarplata
#     lyudi[otdel] = lyudi.get(otdel, 0) + 1
# srednee = {}
# for otdel in summa:
#     srednee[otdel] = summa[otdel] / lyudi[otdel]
# print(srednee)









# numbers = [1, 2, 3, 4, 5]
# rezult = []
# for n in numbers:
#     rezult.append(n ** 2)



# numbers = [1, 2, 3, 4, 5]
# rezult = [n ** 2 for n in numbers]
# print(rezult)



# numbers = [1, 2, 3, 4, 5]
# calculation = []
# for n in numbers:
#     calculation.append(n * 2) 
# print(calculation)







# voleboy = [
#      {"name": "Аня", "dept": "1",},
#      {"name": "Иван", "dept": "2",}
#  ]
# footboool = [
#      {"name": "Аня", "dept": "1",},
#      {"name": "Иван", "dept": "2",},
#      {"name": "серега пират", "dept": "2",} 
# ]
# v_names = [x["name"] for x in voleboy]
# f_names = [x["name"] for x in footboool]
# all_names = set(v_names+f_names)
# for name in all_names:
#     if name in v_names and f_names:
#         print( name, "в каждом кружке")
#     else:
#         print(name, " только в одноим") 






# Phone = [
#     {"contact": "Амиру", "number": "+926120121"},
#     {"contact": "Мусу Туф Туф", "number": "+63527788"},
#     {"contact": "Шаманчик", "number": "+662348"},
#     {"contact": "Владыка", "number": "+6698234"}
# ]

# for item in Phone:
#     for key in item:
#         print(f"{key}: {item[key]}")
# print("Весь телефон показан")






# Вопросы:
# Почему проверка x in set быстрее х  in list думаю потому что х в сет работает с небольшими параметрами или базами и быстрее отвечает на запрос когда через list можно большие параметры делать
# d"x" отличается от .get d "x" тем что с гет можно дополтельный параметр рядом написать а не тем чем является только х
# почему список нельзя сделать ключом словаря?  я думаю потому что наверное слишком много памяти будет занимать ключ и это будет не выгодно самому процессу
